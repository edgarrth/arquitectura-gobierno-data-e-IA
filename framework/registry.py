"""Local, versioned framework configuration and planning. No network or execution of imported code."""
from pathlib import Path
import argparse, json, re
from . import read, write, validate, bundled, digest, require, selected_controls, risk_classify, architecture_check, flow_check, dependency_impact, DATA_TYPES, BASE

CONSUMERS={
 'ax-data-gov':'Seleccionar controles y producir expedientes/evidencias.',
 'ax-arch-kit':'Dibujar flujos autorizados y fronteras de acceso; separar diseño y enforcement.',
 'ax-create-proj':'Implementar controles aplicables; pruebas negativas de acceso, expiración y joins; separar entrenamiento/inferencia.',
 'ax-audit-code':'Auditar controles implementados y pruebas; reportar evidencia, no autoaprobar.',
 'ax-security-kit':'Verificar permisos efectivos, minimización, aislamiento y autorización fuera del LLM.',
 'ax-assessment':'Reusar evidencia en capacidades; instrumentos AX derivados, no evaluación oficial.',
 'ax-domain-kit':'Relacionar IDs de dominio de datos, capacidades y bounded contexts sin igualarlos.',
 'ax-tech-strategy':'Priorizar brechas y remediaciones sin recalcular riesgo con otra metodología.',
 'ax-team-kit':'Asignar roles canónicos, responsables y segregación.'}

def version_path(ws,version):
    require(isinstance(version,str) and re.fullmatch(r"\d+\.\d+\.\d+",version),'Versión inválida')
    return ws/'frameworks'/version/'framework.json'

def save_version(ws,pack):
    validate(pack);p=version_path(ws,pack['version'])
    if p.exists(): require(digest(read(p))==digest(pack),'Versión existente con contenido distinto; incrementar versión')
    else: write(p,pack,replace=False)
    return p

def active(ws):
    path=ws/'config/governance-pack.json'
    if not path.exists(): write(path,bundled(),replace=False)
    return validate(read(path))

def plan(pack,case,consumer):
    require(consumer in CONSUMERS or consumer=='framework','Consumidor inválido')
    raw=case.get('assets',[]);require(isinstance(raw,list),'assets debe ser lista')
    assets={a['id']:a for a in raw};require(len(assets)==len(raw),'IDs de activo duplicados')
    profile=case.get('profile',next(k for k,v in pack['profiles'].items() if v['default']))
    require(profile in pack['profiles'],'Perfil inválido')
    rows=[]
    for a in assets.values():
        controls=selected_controls(pack,a)
        rows.append({'id':a['id'],'asset_hash':digest(a),'layer':a.get('layer'),'role_assignments':a.get('roles',{}),'risk':risk_classify(a.get('risk_context'),pack) if a.get('type') not in DATA_TYPES else None,'controls':[{'id':c['id'],'title':c['title'],'method':c['method'],'mandatory':c['mandatory'],'severity':c['severity'],'origin':c['origin'],'evidence_required':c.get('evidence_required'),'control_hash':digest(c),'declarative_check':architecture_check(c['id'],a,assets,pack) if c['method']=='architecture' else None} for c in controls]})
    flows=[dict(x,allowed=flow_check(x['source'],x['target'],pack)) for x in case.get('flows',[])]
    return {'pack_id':pack['id'],'pack_version':pack['version'],'pack_hash':digest(pack),'pack_status':pack['status'],'profile':profile,'consumer':consumer,'task':CONSUMERS.get(consumer,'Gobierno operativo'),'assets':rows,'flows':flows,'roles':pack['roles'],'policy_refs':[{'id':p['id'],'origin':p['origin']} for p in pack['policies']],'affected_assets':dependency_impact(assets,case.get('changed',[])),'note':'Plan candidato. No autoriza accesos ni acredita conformidad; validar implementación y adjudicar evidencia.'}

def parser():
    p=argparse.ArgumentParser(prog='framework',description=__doc__);p.add_argument('operation',choices=['status','list','validate','import','export','diff','activate','rollback','plan']);p.add_argument('--input',type=Path);p.add_argument('--out',type=Path);p.add_argument('--version');return p

def execute(ws,args,consumer='framework'):
    a=parser().parse_args(args);ws=Path(ws).absolute();op=a.operation;pack=active(ws)
    if op=='status':r={'id':pack['id'],'version':pack['version'],'hash':digest(pack),'status':pack['status'],'file':str(ws/'config/governance-pack.json')}
    elif op=='list':r={'active':pack['version'],'bundled':bundled()['version'],'versions':sorted(x.parent.name for x in (ws/'frameworks').glob('*/framework.json'))}
    elif op=='validate':r={'valid':True,'version':validate(read(a.input) if a.input else pack)['version']}
    elif op=='import':
        require(a.input is not None,'--input framework.json requerido');new=validate(read(a.input));save_version(ws,pack);path=save_version(ws,new);r={'imported':new['version'],'path':str(path),'active':pack['version']}
    elif op in ('activate','rollback'):
        require(a.version,'--version requerido');new=validate(read(version_path(ws,a.version)));save_version(ws,pack);write(ws/'config/governance-pack.json',new);r={'active':new['version'],'previous':pack['version'],'hash':digest(new)}
    elif op=='export':
        require(a.out is not None,'--out requerido');new=validate(read(version_path(ws,a.version))) if a.version else pack;write(a.out,new,replace=False);return {'exported':str(a.out),'version':new['version']}
    elif op=='diff':
        require(a.input or a.version,'--input o --version requerido');new=validate(read(a.input) if a.input else read(version_path(ws,a.version)));oldc={x['id']:x for x in pack['controls']};newc={x['id']:x for x in new['controls']};r={'from':pack['version'],'to':new['version'],'added':sorted(newc.keys()-oldc.keys()),'removed':sorted(oldc.keys()-newc.keys()),'changed':sorted(k for k in oldc.keys()&newc.keys() if oldc[k]!=newc[k]),'sections_changed':sorted(k for k in pack.keys()|new.keys() if pack.get(k)!=new.get(k))}
    else:
        require(a.input,'--input JSON de caso requerido');r=plan(pack,read(a.input),consumer)
    if a.out:write(a.out,r,replace=False)
    return r
