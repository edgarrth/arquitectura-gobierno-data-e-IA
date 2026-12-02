"""Canonical AX governance rules. Pure, local, no permissions or approval granted.
The rules are AX operational extensions and thematic mappings, not official instruments.
"""
from __future__ import annotations
import argparse
import copy
from datetime import date, datetime, timezone, timedelta
import hashlib
import json
import math
import os
from pathlib import Path
import re
import tempfile

BASE=Path(__file__).resolve().parent
DATA_TYPES={'dataset','data-product'}
TIERS=['T0','T1','T2','T3','T4']


def require(ok,message):
    if not ok: raise ValueError(message)


def read(path):
    p=Path(path)
    require(p.is_file() and not any(x.is_symlink() for x in (p,*p.parents)) and p.stat().st_size<=16_000_000,'Archivo JSON regular requerido')
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,'Clave JSON duplicada: '+k);d[k]=v
        return d
    d=json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=pairs,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('Número no finito')))
    digest(d);return d


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def write(path,obj,replace=True):
    p=Path(path).absolute();require(not any(x.is_symlink() for x in (p,*p.parents)),'Ruta con enlace simbólico')
    p.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    fd,tmp=tempfile.mkstemp(dir=p.parent,prefix='.ax-governance-')
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2,allow_nan=False);f.write('\n')
        if replace:os.replace(tmp,p)
        else:
            try:os.link(tmp,p)
            except FileExistsError:return False
        return True
    finally:
        if os.path.exists(tmp):os.unlink(tmp)


def iso(v):return date.fromisoformat(v)
def today():return datetime.now(timezone.utc).date().isoformat()
def nonempty(v):return isinstance(v,str) and bool(v.strip())
def integer(v,a,b):return type(v) is int and a<=v<=b


def field(obj,path):
    for key in path.split('.'):
        if not isinstance(obj,dict) or key not in obj:return None
        obj=obj[key]
    return obj


def condition(obj,c):
    v=field(obj,c['field'])
    if v is None:return None
    if 'equals' in c:return type(v) is type(c['equals']) and v==c['equals']
    if 'in' in c:return v in c['in']
    if 'present' in c:return bool(v)==c['present']
    raise ValueError('Operador de aplicabilidad no soportado')


def applicable(control,asset):
    """Exclude only a proven false predicate; unknown remains in scope."""
    if asset.get('type') not in control['applies_to']:return False
    return not any(condition(asset,c) is False for c in control.get('when',[]))


def selected_controls(pack,asset):
    return [c for c in pack['controls'] if applicable(c,asset)]


def validate(pack,metric_ids=None):
    require(pack.get('schema_version')==1 and pack.get('id')=='ax-data-ai-governance','Framework incompatible')
    require(re.fullmatch(r'\d+\.\d+\.\d+',pack.get('version','')),'Versión SemVer requerida')
    require(pack.get('status') in ('draft','approved'),'Estado de pack inválido')
    if pack['status']=='approved':require(nonempty(pack.get('approved_by')) and nonempty(pack.get('approval_ref')) and iso(pack['approved_at'])<=iso(today()),'Aprobación de política no registrada')
    def unique(rows):
        ids=[x['id'] for x in rows];require(all(nonempty(i) for i in ids) and len(ids)==len(set(ids)),'IDs duplicados o inválidos');return set(ids)
    refs=unique(pack['sources']);roles=unique(pack['roles']);policies=unique(pack['policies']);unique(pack['controls'])
    require(all(set(v)<=refs for v in pack['methodology']['references'].values()),'Referencia metodológica desconocida')
    require(set(pack['profiles'])=={'agile','traditional'} and all(x['review']=='risk-based' and x['artifact']=='ai-release-pack' and set(x)<={'delivery','artifact','review','default'} for x in pack['profiles'].values()),'Los perfiles no pueden alterar controles o aprobaciones')
    require(sum(x['default'] is True for x in pack['profiles'].values())==1,'Un perfil predeterminado requerido')
    a=pack['data_architecture'];ls=set(a['layers']);require(ls=={'bronze','silver','gold','quarantine','ai_semantic','exploratory'},'Capas inválidas')
    require(set(a['structured_semantic_sources'])=={'silver','gold'} and set(a['semantic_sources'])=={'silver','gold','governed_documents'},'AI Semantic: fuentes no permitidas')
    require(set(a['exploratory_sources'])=={'silver','gold','synthetic','authorized_external'},'Exploratory: fuentes no permitidas')
    require(a['prefer_gold_for_official_metrics'] is True and set(a['prohibited_production_sources'])=={'bronze','quarantine','exploratory'},'Política de consumo inconsistente')
    allowed_flows={'source':{'bronze'},'bronze':{'silver','quarantine'},'silver':{'gold','quarantine','ai_semantic','exploratory'},'gold':{'ai_semantic','exploratory'},'quarantine':{'silver'},'governed_documents':{'ai_semantic'},'authorized_external':{'exploratory'},'synthetic':{'exploratory'}}
    require(set(a['flows'])==set(allowed_flows) and all(set(v)==allowed_flows[k] for k,v in a['flows'].items()),'Flujo de datos incompatible con baseline')
    require(set(a['exploratory_ttl_days'])=={'analysis','poc','training','research'} and all(integer(x,1,3650) for x in a['exploratory_ttl_days'].values()),'TTL inválido')
    for r in pack['access_rules']:
        require(r['role'] in roles|{'*'} and r['layer'] in ls|{'*'} and r['effect'] in ('allow','deny') and r['policy_id'] in policies,'Regla de acceso inválida')
        require(not (r['effect']=='allow' and r['role'] in ('production-agent','*') and r['layer']!='ai_semantic'),'Acceso productivo directo no permitido')
    for c in pack['controls']:
        require(c['origin'] in {'derived-control','corporate-policy','ax-extension','official-requirement','official-guidance'},'Procedencia no reconocida')
        require(c['references'] and c['method'] in {'manual','quality','metric','access','architecture'},'Método/referencias inválidos')
        require(type(c['mandatory']) is bool and type(c['exceptionable']) is bool and c['severity'] in ('critical','high','medium','low'),'Severidad/obligatoriedad inválida')
        require(not (c['severity']=='critical' and c['exceptionable']),'Control crítico no exceptuable')
        if c.get('policy_id'):require(c['policy_id'] in policies,'Control refiere política inexistente')
        for pred in c.get('when',[]):require(nonempty(pred.get('field')) and len(set(pred)&{'equals','in','present'})==1,'Predicado inválido')
        if c['method']=='metric':
            require(c.get('threshold_kind')=='release_gate' and c.get('operator') in ('>=','<=','=='),'Gate de métrica inválido')
            if metric_ids is not None:require(c['metric_id'] in metric_ids,'Métrica desconocida: '+c['metric_id'])
            if pack['status']=='approved' and c['mandatory']:require(type(c['threshold']) in (int,float) and math.isfinite(c['threshold']) and nonempty(c.get('threshold_ref')) and integer(c.get('min_cases'),1,1000000000),'Umbral y muestra requieren aprobación')
    risk=pack['risk_policy'];require(set(risk['tiers'])==set(TIERS) and set(risk['tier_by_impact'])==set('12345'),'Tiers incompletos')
    require([int(risk['tier_by_impact'][str(i)][1]) for i in range(1,6)]==sorted([int(risk['tier_by_impact'][str(i)][1]) for i in range(1,6)],reverse=True),'Impacto no monotónico')
    require(risk['tier_by_impact']['5']=='T1','Impacto crítico debe escalar a T1')
    bands=risk['matrix_bands'];require([b['max'] for b in bands]==sorted(set(b['max'] for b in bands)) and bands[-1]['max']==25,'Bandas de riesgo inválidas')
    expected={f'{i}:{j}':next(b['rating'] for b in bands if i*j<=b['max']) for i in range(1,6) for j in range(1,6)}
    require(expected==pack['risk_matrix'],'Matriz y bandas de riesgo inconsistentes')
    require(any(c.get('field')=='prohibited_use' and c.get('equals') is True and c.get('tier')=='T0' for c in risk['escalations']),'Uso prohibido debe bloquear')
    for critical in ('critical_financial_decision','irreversible_action'):
        require(any(c.get('field')==critical and c.get('equals') is True and c.get('tier') in ('T0','T1') for c in risk['escalations']),'Escalamiento crítico obligatorio ausente')
    require(any(c.get('field')=='autonomy_level' and (c.get('equals')=='A4' or 'A4' in c.get('in',[])) and c.get('tier') in ('T0','T1') for c in risk['escalations']),'A4 requiere escalamiento crítico')
    require(all(set(v)<=roles for v in pack['lifecycle']['approval_by_tier'].values()),'Rol de aprobación desconocido')
    require('independent-validator' in pack['lifecycle']['approval_by_tier']['T1'],'Validación independiente T1 obligatoria')
    return pack


def bundled():
    p=read(BASE/'framework.json');m=read(BASE/'manifest.json');require(m['framework_hash']==digest(p) and m['version']==p['version'] and m['runtime_sha256']==hashlib.sha256((BASE/'__init__.py').read_bytes()).hexdigest() and m['registry_sha256']==hashlib.sha256((BASE/'registry.py').read_bytes()).hexdigest(),'Integridad del framework distribuido inválida');return validate(p)


def risk_classify(context,pack):
    context=context or {};rp=pack['risk_policy'];missing=[]
    for k in rp['required_context']:
        v=context.get(k)
        if k=='impact':ok=integer(v,1,5)
        elif k=='autonomy_level':ok=v in rp['autonomy']
        else:ok=type(v) is bool
        if not ok:missing.append(k)
    triggers=[c for c in rp['escalations'] if condition(context,c) is True]
    if context.get('prohibited_use') is True:return {'status':'BLOCKED','effective_tier':'T0','missing':missing,'escalations':triggers,'origin':'ax-extension'}
    if missing:return {'status':'INCOMPLETE','effective_tier':None,'missing':missing,'escalations':triggers,'origin':'ax-extension'}
    base=rp['tier_by_impact'][str(context['impact'])];tier=min([base]+[x['tier'] for x in triggers],key=TIERS.index)
    return {'status':'CLASSIFIED','base_tier':base,'effective_tier':tier,'escalations':triggers,'approval_roles':pack['lifecycle']['approval_by_tier'][tier],'origin':'ax-extension','note':'Clasificación técnica candidata; no aceptación de riesgo.'}


def individual_risk(probability,impact,pack):
    require(integer(probability,1,5) and integer(impact,1,5),'Escalas de riesgo 1–5 requeridas')
    return {'score':probability*impact,'rating':pack['risk_matrix'][f'{probability}:{impact}'],'origin':'ax-extension'}


def approval_current(a,as_of,asset=None):
    if not isinstance(a,dict):return False
    try:
        return all(nonempty(a.get(k)) for k in ('approved_by','approval_ref','purpose','asset_hash')) and (asset is None or a['asset_hash']==digest({k:v for k,v in asset.items() if k!='authorization'})) and iso(a['approved_at'])<=iso(as_of)<=iso(a['valid_until'])
    except (ValueError,KeyError,TypeError):return False


def flow_check(source,target,pack):
    return target in pack['data_architecture']['flows'].get(source,[])


def validate_semantic(asset,registry,pack,as_of=None):
    """Validate declared publication and source binding, not database authorization."""
    as_of=as_of or today();issues=[];missing=[]
    def fail(msg):issues.append(msg)
    def pending(msg):missing.append(msg)
    if asset.get('layer')!='ai_semantic':fail('Activo no pertenece a ai_semantic')
    sem=asset.get('semantic') or {};src=sem.get('sources',[])
    if not src:pending('Fuentes semánticas')
    if sem.get('access_mode')!='read_only':fail('Canal semántico debe ser read_only')
    if not approval_current(asset.get('authorization'),as_of,asset):pending('Autorización de publicación vigente y ligada a hash')
    if not asset.get('owner') or not sem.get('grain') or not sem.get('description') or not sem.get('allowed_purposes'):pending('Owner, granularidad, descripción y finalidades requeridos')
    if not sem.get('view'):pending('Vista o servicio autorizado')
    if not sem.get('access_policy_ref'):pending('Referencia de política efectiva de filas/columnas')
    allowed=pack['data_architecture']['semantic_sources'];byid={}
    for r in src:
        ident=r.get('asset_id');source=registry.get(ident)
        if not ident or ident in byid:fail('Fuente duplicada o sin ID');continue
        byid[ident]=source
        if r.get('layer') not in allowed:fail('Capa de fuente no autorizada: '+str(r.get('layer')))
        if not source:pending('Fuente no registrada: '+str(ident));continue
        if source.get('layer')!=r.get('layer') or not flow_check(source.get('layer'),'ai_semantic',pack):fail('Capa real de fuente inválida: '+ident)
        if r.get('asset_hash')!=digest(source):fail('Fuente cambió: '+ident)
        if not approval_current(source.get('authorization'),as_of,source):pending('Fuente sin autorización vigente: '+ident)
        elif source['authorization']['purpose'] not in ('ai-consumption','semantic-publication'):fail('Fuente sin propósito IA: '+ident)
        if source.get('layer')=='gold' and not source.get('certification_ref'):pending('Gold sin referencia de certificación: '+ident)
        if not source.get('quality_ref'):pending('Fuente sin evidencia de calidad: '+ident)
    columns=sem.get('columns',[]);names=set()
    if not columns:pending('Columnas semánticas aprobadas')
    for c in columns:
        n=c.get('name')
        if not nonempty(n) or n in names:fail('Columna semántica duplicada/inválida');continue
        names.add(n);origin=byid.get(c.get('source_asset_id'))
        if not c.get('description') or not c.get('classification'):pending('Metadatos de columna incompletos: '+n)
        if c.get('classification') in ('secret','authentication-secret','prohibited'):fail('Columna prohibida: '+n)
        if origin is not None:
            cols={x['name'] for x in origin.get('schema',{}).get('columns',[])}
            if c.get('source_column') not in cols:fail('Columna fuente inexistente: '+n)
            if c.get('source_column') not in origin.get('authorized_columns',[]):fail('Columna fuente no autorizada: '+n)
        else:pending('Origen de columna no verificable: '+n)
    for key in sem.get('primary_key',[]):
        if key not in names:fail('Clave semántica desconocida')
    for r in sem.get('relationships',[]):
        target=registry.get(r.get('target_asset_id'))
        if not target:pending('Relación a activo no registrado');continue
        if target.get('layer')!='ai_semantic':fail('Join debe apuntar a otro activo semántico')
        if not approval_current(target.get('authorization'),as_of,target):pending('Join a activo sin autorización vigente')
        if r.get('local_key') not in names or r.get('target_key') not in {x['name'] for x in target.get('semantic',{}).get('columns',[])}:fail('Clave de relación no expuesta')
        if r.get('cardinality') not in ('one_to_one','many_to_one','one_to_many','many_to_many') or not nonempty(r.get('approval_ref')):pending('Cardinalidad y aprobación de relación requeridas')
        if r.get('target_asset_hash')!=digest(target):fail('Relación cambió o no está ligada a la versión')
    for m in sem.get('metrics',[]):
        if not m.get('id') or not m.get('definition_ref'):pending('Definición de métrica incompleta')
        if m.get('official') and not any(x and x.get('layer')=='gold' and x.get('certification_ref') for x in byid.values()):fail('KPI oficial requiere definición Gold certificada')
    return {'status':'FAIL' if issues else 'INCOMPLETE' if missing else 'PASS','violations':issues,'missing':missing,'note':'PASS solo coherencia declarativa. Permisos, calidad y aprobación institucional requieren evidencia externa.'}


def exploratory_check(asset,registry,pack,as_of=None):
    as_of=as_of or today();issues=[];missing=[];e=asset.get('exploratory') or {};ttl=pack['data_architecture']['exploratory_ttl_days'].get(e.get('purpose'))
    if asset.get('layer')!='exploratory':issues.append('No es activo exploratorio')
    if not asset.get('owner') or not ttl or not e.get('lineage_ref'):missing.append('Owner, propósito y linaje requeridos')
    if e.get('production_consumption') is not False:issues.append('Consumo productivo no permitido')
    if not e.get('deletion_policy_ref'):missing.append('Evidencia de política de eliminación')
    try:
        created=iso(e['created_at']);expires=iso(e['expires_at']);day=iso(as_of)
        if created>day or expires<=created or expires<=day:issues.append('Fechas inválidas o TTL vencido')
        if ttl and (expires-created).days>ttl:issues.append('TTL superior al configurado')
    except (KeyError,ValueError,TypeError):missing.append('Fechas de creación y expiración requeridas')
    sources=e.get('sources',[])
    if not sources:missing.append('Fuentes de exploración requeridas')
    for s in sources:
        if s.get('layer') not in pack['data_architecture']['exploratory_sources']:issues.append('Origen exploratorio prohibido');continue
        if s['layer'] in ('silver','gold'):
            a=registry.get(s.get('asset_id'))
            if not a:missing.append('Fuente corporativa no registrada')
            elif a.get('layer')!=s['layer'] or s.get('asset_hash')!=digest(a):issues.append('Fuente cambió o capa no coincide')
            elif not approval_current(a.get('authorization'),as_of,a):missing.append('Fuente corporativa sin autorización vigente')
            elif a['authorization']['purpose'] not in ('exploratory','training','analysis','research','poc'):issues.append('Finalidad de fuente no permite exploración')
        elif not s.get('authorization_ref'):missing.append('Referencia de origen externo/sintético')
    if e.get('promoted_model') and not e.get('governed_training_artifact_ref'):missing.append('Preservar artefacto reproducible en registro gobernado')
    return {'status':'FAIL' if issues else 'INCOMPLETE' if missing else 'PASS','violations':issues,'missing':missing,'note':'No elimina datos. La plataforma ejecuta TTL y retención aprobada.'}


def architecture_check(control_id,asset,registry,pack,as_of=None):
    as_of=as_of or today();issues=[];missing=[]
    if control_id=='DAT-SEM-001':return validate_semantic(asset,registry,pack,as_of)
    if control_id=='DAT-EXP-001':return exploratory_check(asset,registry,pack,as_of)
    if control_id=='DAT-GOLD-001':
        if not asset.get('certification_ref') or not approval_current(asset.get('authorization'),as_of,asset):missing.append('Certificación interna y autorización vinculada vigentes')
    elif control_id=='AI-016':
        r=risk_classify(asset.get('risk_context'),pack)
        if r['status']=='BLOCKED':issues.append('Caso prohibido')
        elif r['status']!='CLASSIFIED':missing.extend(r['missing'])
        elif r['effective_tier']=='T1' and not asset.get('independent_validation_ref'):missing.append('Validación independiente requerida')
    elif control_id=='AI-017':
        comps=asset.get('components',[]);seen=set()
        if not comps:missing.append('Registro versionado de componentes')
        for c in comps:
            if not all(nonempty(c.get(k)) for k in ('id','type','version','artifact_ref')):missing.append('Componente sin versión/referencia')
            if c.get('id') in seen:issues.append('ID de componente duplicado')
            seen.add(c.get('id'))
            if c.get('type')=='tool' and not c.get('authorization_ref'):missing.append('Herramienta sin política de autorización')
        if asset.get('type') in ('agent','sql-agent','multi-agent','engineering-agent') and not asset.get('guardrails_ref'):missing.append('Evidencia de guardrails y límites operativos')
    elif control_id=='AI-018':
        env=asset.get('environment');sources=asset.get('sources',[])
        if env not in ('production','development','test','qa','poc','research'):missing.append('Ambiente no clasificado')
        if not sources:missing.append('Fuentes aprobadas no declaradas')
        for ident in sources:
            if not isinstance(ident,str) or ident not in registry:missing.append('Fuente no registrada');continue
            source=registry[ident]
            if env=='production' and source.get('layer')!='ai_semantic':issues.append('Agente productivo fuera de AI Semantic: '+ident)
            elif source.get('layer')=='ai_semantic':
                r=validate_semantic(source,registry,pack,as_of);issues.extend(r['violations']);missing.extend(r['missing'])
            elif source.get('layer')=='exploratory' and env!='production':
                r=exploratory_check(source,registry,pack,as_of);issues.extend(r['violations']);missing.extend(r['missing'])
            else:issues.append('Fuente de agente no permitida: '+ident)
    else:missing.append('Sin ejecutor local para el control')
    return {'status':'FAIL' if issues else 'INCOMPLETE' if missing else 'PASS','violations':issues,'missing':missing,'note':'Evaluación declarativa, exige adjudicación humana y evidencia efectiva.'}


def quality_summary(results,total_rows,failed_union=None):
    """One rule-row is one eligible check. Unmeasured counts remain explicit."""
    require(type(total_rows) is int and total_rows>=0,'Filas inválidas')
    expected=len(results)*total_rows;measured=passed=0
    for r in results:
        v=r.get('violations');n=r.get('rows')
        if r.get('status')!='INCOMPLETE' and type(v) is int and type(n) is int:
            require(0<=v<=n==total_rows,'Unidad de calidad inválida');measured+=n;passed+=n-v
    complete=expected>0 and measured==expected
    if failed_union is not None:require(type(failed_union) is int and 0<=failed_union<=total_rows,'Unión de fallas inválida')
    return {'origin':'ax-extension','simple':passed/measured if measured else None,'acid':(total_rows-failed_union)/total_rows if complete and failed_union is not None else None,'coverage':measured/expected if expected else None,'evaluated_checks':measured,'expected_checks':expected,'passed_checks':passed,'evaluated_rows':total_rows,'distinct_failed_rows':failed_union if complete else None,'failed_rules':sum(r.get('status')=='FAIL' for r in results),'critical_failures':sum(r.get('status')=='FAIL' and r.get('severity')=='critical' for r in results),'status':'COMPLETE' if complete else 'INCOMPLETE'}


def weighted_quality(items):
    ids=set();total=weighted=0;unknown=[]
    for x in items:
        require(nonempty(x.get('id')) and x['id'] not in ids,'Activo de calidad duplicado');ids.add(x['id'])
        w=x.get('weight');require(type(w) in (float,int) and math.isfinite(w) and w>0,'Peso positivo requerido')
        total+=w;q=x.get('score')
        if x.get('coverage')!=1 or not isinstance(q,(int,float)) or isinstance(q,bool) or not 0<=q<=1:unknown.append(x['id'])
        else:weighted+=w*q
    return {'score':weighted/total if total and not unknown else None,'unknown':unknown,'weight_sum':total,'origin':'ax-extension'}


def dependency_impact(registry,changed):
    seen=set(changed);front=set(changed)
    while front:
        next_ids=set()
        for aid,a in registry.items():
            if aid in seen:continue
            deps={x for x in a.get('sources',[]) if isinstance(x,str)}|{x.get('asset_id') for x in (a.get('semantic') or {}).get('sources',[])}|{x.get('asset_id') for x in (a.get('exploratory') or {}).get('sources',[])}|{x.get('target_asset_id') for x in (a.get('semantic') or {}).get('relationships',[])}
            if deps & front:next_ids.add(aid)
        seen|=next_ids;front=next_ids
    return sorted(seen-set(changed))


def semantic_context(registry,ids,pack,as_of=None):
    """Return metadata only for explicit approved asset IDs; no SQL execution."""
    out=[];require(ids and len(ids)==len(set(ids)),'Seleccionar IDs semánticos únicos')
    for aid in ids:
        require(aid in registry,'Activo desconocido: '+aid);a=registry[aid];r=validate_semantic(a,registry,pack,as_of)
        require(r['status']=='PASS','Activo semántico no elegible: '+aid+' '+str(r))
        sem=copy.deepcopy(a['semantic']);sem.pop('sources',None)
        # Avoid leaking physical locations, source identities or unapproved column definitions.
        for c in sem.get('columns',[]):
            c.pop('source_asset_id',None);c.pop('source_column',None)
        out.append({'asset_id':aid,'asset_hash':digest(a),'semantic':sem})
    return {'framework_hash':digest(pack),'assets':out,'note':'Contexto de metadatos; un servicio debe autenticar identidad, autorizar filas/columnas, validar AST y ejecutar con credenciales read-only.'}
