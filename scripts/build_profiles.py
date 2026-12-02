"""Build operational guidance, never change the executable governance pack."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
REFS={'stages':'lifecycle.stages','release':'lifecycle.release_conditions','approvals':'lifecycle.approval_by_tier','risk':'risk_policy','controls':'controls','access':'access_rules'}
FIELDS={'schema_version','origin','framework_id','framework_version','scope','policy_refs','canonical_refs','artifact','id','title','goal','rhythm','stages','fast_track','practices'}
STAGE_FIELDS={'id','review','entry','activities','evidence','exit','payments_example','on_gap'}

def require(ok,msg):
    if not ok:raise ValueError(msg)

def validate_profile(d,p,ident):
    def text(s):return isinstance(s,str) and bool(s.strip())
    require(isinstance(d,dict) and set(d)==FIELDS,'Perfil: campos no reconocidos o faltantes')
    require(d['schema_version']==1 and d['origin']=='ax-extension' and d['scope']=='operational-guidance-only','El perfil es solo guía AX')
    require(d['id']==ident and ident in p['profiles'] and d['framework_id']==p['id'] and d['framework_version']==p['version'],'Identidad o versión incompatible')
    require(d['artifact']==p['profiles'][ident]['artifact'] and d['canonical_refs']==REFS,'No redefinir artefacto, riesgo, gates, controles ni aprobaciones')
    require(len(d['policy_refs'])==len(set(d['policy_refs'])) and set(d['policy_refs'])=={x['id'] for x in p['policies']},'Referencias de política no canónicas')
    require(all(text(d[k]) for k in ('title','goal','rhythm')),'Descripción requerida')
    require(isinstance(d['stages'],list) and [x['id'] for x in d['stages']]==p['lifecycle']['stages'],'Etapas canónicas completas y ordenadas requeridas')
    roles={r['id'] for r in p['roles']}
    for s in d['stages']:
        require(set(s)==STAGE_FIELDS and all(text(s[k]) for k in ('review','entry','exit','payments_example','on_gap')),'Etapa incompleta o con reglas propias')
        require(isinstance(s['activities'],list) and s['activities'] and all(set(a)=={'role','action'} and a['role'] in roles and text(a['action']) for a in s['activities']),'Actividad o rol inválido')
        require(isinstance(s['evidence'],list) and s['evidence'] and all(text(x) for x in s['evidence']),'Evidencia requerida')
    f=d['fast_track'];require(set(f)=={'position','candidate_tiers','conditions','if_not_met'} and f['candidate_tiers']==['T3','T4'] and text(f['position']) and text(f['if_not_met']) and isinstance(f['conditions'],list) and len(f['conditions'])>=4 and all(text(v) for v in f['conditions']),'Fast track: solo coordinación T3/T4, nunca exención')
    require(isinstance(d['practices'],list) and d['practices'] and all(set(x)=={'title','text'} and text(x['title']) and text(x['text']) for x in d['practices']),'Prácticas inválidas')
    return d

def load_profiles(p):
    result={k:validate_profile(json.loads((ROOT/f'framework/profiles/{k}.json').read_text(encoding='utf-8')),p,k) for k in ('traditional','agile')}
    require(result['traditional']['fast_track']['conditions']==result['agile']['fast_track']['conditions'],'Fast track debe conservar condiciones comunes')
    return result

def generate_profiles(p,emit,table,check):
    profiles=load_profiles(p)
    head='\n> Guía operativa propia AX, generada desde `framework/profiles/`. No es una metodología oficial de DAMA, DCAM, ISO ni NIST. No modifica el framework ejecutable; los controles, gates y aprobaciones se resuelven desde el pack efectivo.\n\n'
    common='[Controles canónicos](../03-risk/ai-controls-catalog.md) · [Riesgo y escalamiento](../03-risk/ai-risk-scoring-matrix.md) · [Roles y aprobaciones](../02-governance/ai-decision-rights-raci.md) · [Arquitectura y acceso](../04-data-governance/access-matrix.md) · [Caso integral de pagos](../examples/payments.md) · [Artefactos](artefactos.md) · [Ciclo de vida de datos](../04-data-governance/data-lifecycle-profiles.md).\n\n'
    gates='\n## Condiciones comunes de release\n\n'+ '\n'.join('- `'+x+'`' for x in p['lifecycle']['release_conditions'])+'\n\nPara soluciones IA, las aprobaciones por tier del pack base son (no aplican automáticamente a un dataset puro):\n\n'+table(['Tier','Roles de aprobación'],[(k,', '.join(v) or 'Bloqueado') for k,v in p['lifecycle']['approval_by_tier'].items()])+'\nLa organización debe verificar la autoridad, identidad, versión, vigencia y segregación. La skill registra y evalúa evidencia; no autoriza el despliegue ni verifica por sí sola el enforcement. Si la política local aprobada difiere, usar el plan y el gate efectivos.\n'
    for name,d in profiles.items():
        text='# '+d['title']+'\n'+head+common+d['goal']+'\n\n**Ritmo:** '+d['rhythm']+'\n'
        for s in d['stages']:
            text+='\n## '+s['id'].capitalize()+' — '+s['review']+'\n\n**Entrada:** '+s['entry']+'\n\n'+table(['Rol canónico','Actividad'],[(a['role'],a['action']) for a in s['activities']])+'\n**Evidencia aplicable:**\n\n'+'\n'.join('- '+x for x in s['evidence'])+'\n\n**Punto de revisión / salida:** '+s['exit']+'\n\n**Si hay brechas:** '+s['on_gap']+'\n\n**Ejemplo (sintético):** '+s['payments_example']+'\n'
        text+=gates+'\n## Fast track\n\n'+d['fast_track']['position']+'\n\nCandidatos: '+', '.join(d['fast_track']['candidate_tiers'])+'.\n\n'+'\n'.join('- '+x for x in d['fast_track']['conditions'])+'\n\n'+d['fast_track']['if_not_met']+'\n'
        for x in d['practices']:text+='\n## '+x['title']+'\n\n'+x['text']+'\n'
        emit('docs/13-perfiles/'+name+'.md',text,check)
    d='# Traditional y Agile: selección del perfil\n'+head+common+'Agile es el perfil predeterminado AX. La organización selecciona por contexto operativo; no por deseo de reducir controles. El caso puede declarar `profile: "agile"` o `profile: "traditional"` al ejecutar `framework plan`. Ambos obtienen los mismos riesgos, controles y flujos para el mismo contexto.\n\n'+table(['Etapa','Traditional','Agile'],[(a['id'],a['review'],b['review']) for a,b in zip(profiles['traditional']['stages'],profiles['agile']['stages'])])+'\n'+table(['Dimensión','Traditional','Agile'],[('Planificación','Hitos y revisiones formales','Discovery, refinement y backlog'),('Evidencia','Vista de expediente por etapa','Acumulada con CI/CD y revisiones'),('Revisión','Hito y cambio relevante','Por evento y necesidad de riesgo'),('Artefactos','Expediente de datos o AI Release Pack según alcance, vistas por destinatario','Expediente de datos o AI Release Pack según alcance, consolidado'),('Fast track','Coordinación abreviada T3/T4','Revisión asíncrona T3/T4'),('Gobierno de datos e IA','Mismas políticas y metadatos','Mismas políticas y metadatos')])+gates+'\n## Cambiar de perfil\n\nSe cambia el modo de coordinación del trabajo, no la clasificación ni la suficiencia de evidencia. Registrar el cambio en el expediente, reutilizar evidencia vigente para la misma versión y volver a evaluar cambios de alcance. El caso de pagos T2 sigue siendo T2 en ambos perfiles; un caso T4 puede agrupar revisiones sin evitar autorización humana.\n\n[Traditional](traditional.md) · [Agile](agile.md).\n'
    emit('docs/13-perfiles/comparison.md',d,check)
    emit('docs/13-perfiles/index.md','# Perfiles de implementación\n\nUn framework de gobierno, dos formas de aplicarlo. Los perfiles son extensiones operativas AX; no dos estándares.\n\n- [Traditional: revisiones formales por etapa](traditional.md)\n- [Agile: gobierno integrado al delivery](agile.md) (predeterminado)\n- [Comparación y selección](comparison.md)\n- [Artefactos mínimos](artefactos.md)\n\n'+common+'Los JSON de perfil describen actividades, evidencia y puntos de coordinación; la documentación se genera desde ellos. El motor conserva la clasificación, gates y controles comunes.\n',check)
