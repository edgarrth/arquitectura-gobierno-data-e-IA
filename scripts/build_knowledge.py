#!/usr/bin/env python3
"""Generate canonical Markdown tables, navigation and a data-only knowledge manifest.
No dependency on agent-skills. The framework JSON remains the policy source.
"""
from pathlib import Path
import argparse, hashlib, json, re, sys, zipfile
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from framework import bundled, digest
from build_profiles import generate_profiles
VERSION='1.3.0'
SOURCE='https://github.com/edgarrth/arquitectura-gobierno-data-e-IA'
GROUPS={'01-strategy':'Estrategia','02-governance':'Gobierno','03-risk':'Riesgos y controles','04-data-governance':'Gobierno de datos','05-model-governance':'Gobierno de modelos','06-genai-agent-governance':'GenAI y agentes','07-security':'Seguridad','08-modelops':'ModelOps y operación','09-audit-compliance':'Auditoría y cumplimiento','10-kpis':'Indicadores y valor','12-reference-architecture':'Arquitecturas de referencia','13-perfiles':'Perfiles y artefactos','examples':'Ejemplo integrado'}

def j(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def cell(v):return str(v).replace('|','\\|').replace('\n',' ')
def table(headers,rows):return '| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+'\n'.join('| '+' | '.join(cell(x) for x in r)+' |' for r in rows)+'\n'
def emit(path,content,check):
 p=ROOT/path;content=content.rstrip()+'\n'
 if check:
  if not p.is_file() or p.read_text(encoding='utf-8')!=content:raise ValueError('Contenido generado desactualizado: '+str(path))
 else:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content,encoding='utf-8')
def generate(check=False):
 p=bundled();h=digest(p);head='\n> Generado desde `framework/framework.json` (v'+p['version']+'); hash `'+h+'`. Pack candidato: no implica aprobación ni certificación. No editar tablas manualmente.\n\n'
 controls=p['controls'];d='# Catálogo canónico de controles\n'+head+'Cada control conserva su ID, procedencia, alcance, condición, método y evidencia. Se selecciona por tipo y condiciones declaradas, no por el perfil de delivery. Un control derivado no es una cláusula oficial. La skill valida evidencias; los controles técnicos se ejecutan en la solución o plataforma.\n\n'
 d+=table(['ID','Control','Método','Severidad','Obligatorio','Exceptuable','Origen'],[(c['id'],c['title'],c['method'],c['severity'],c['mandatory'],c['exceptionable'],c['origin']) for c in controls])
 d+='\n## Aplicabilidad y evidencia\n\n'
 for c in controls:
  d+='### '+c['id']+' — '+c['title']+'\n\n'
  d+='- Aplica a: '+', '.join(c['applies_to'])+'.\n- Condiciones: `'+j(c.get('when',[]))+'`.\n- Evidencia: '+c['evidence_required']+'.\n- Referencias: '+'; '.join(r['source']+' '+r['version']+' — '+r['locator'] for r in c['references'])+'.\n'
  if c['method']=='metric':d+='- Gate: `'+c['metric_id']+' '+c['operator']+' '+str(c['threshold'])+'`; mínimo de casos: '+str(c['min_cases'])+'. Umbral nulo: pendiente de aprobación, no PASS.\n'
  d+='\n'
 emit('docs/03-risk/ai-controls-catalog.md',d,check)
 r=p['risk_policy'];d='# Clasificación de solución y matriz de riesgos\n'+head+'Métodos AX; no son fórmulas oficiales de ISO, NIST ni DAMA. El tier de solución y el score de riesgo individual son distintos. Si falta contexto, el tier queda sin determinar, salvo un uso prohibido que bloquea. Se elige el tier más restrictivo de base y escalamiento.\n\n## Tiers\n\n'+table(['Tier','Tratamiento'],r['tiers'].items())+'\n## Impacto y tier base\n\n'+table(['Impacto','Descripción','Tier base'],[(k,v,r['tier_by_impact'][k]) for k,v in r['impact_scale'].items()])+'\n## Autonomía\n\n'+table(['Nivel','Descripción'],r['autonomy'].items())+'\n## Escalamientos\n\n'+table(['Campo','Condición','Tier'],[(c['field'],j(c.get('equals',c.get('in'))),c['tier']) for c in r['escalations']])+'\nContexto requerido: '+', '.join(r['required_context'])+'.\n\n## Riesgo individual\n\nProbabilidad × impacto. Evaluar riesgo inherente y residual por separado con evidencia; no reducir el score por un factor arbitrario.\n\n'+table(['Probabilidad','Descripción'],r['probability_scale'].items())+'\n'+table(['P / I','1','2','3','4','5'],[(i,*[p['risk_matrix'][f'{i}:{k}'] for k in range(1,6)]) for i in range(1,6)])+'\n'+table(['P × I máximo','Calificación'],[(b['max'],b['rating']) for b in r['matrix_bands']])+'\nEjemplo: impacto 3, A1, datos sensibles, sin acción irreversible ni decisión financiera crítica ni uso prohibido: base T3, efectivo T2. P=3 e I=5 en un riesgo individual: score 15, alto.\n'
 emit('docs/03-risk/ai-risk-scoring-matrix.md',d,check)
 d='# Roles y derechos de decisión\n'+head+'Modelo operativo federado recomendado. Los roles son identificadores operativos AX derivados de referencias reconocidas; la organización asigna personas y delegaciones. No usar la skill como aprobador. Separar validación independiente y ejecución cuando corresponda.\n\n'+table(['ID','Responsabilidad','Origen'],[(v['id'],v['responsibility'],v['origin']) for v in p['roles']])+'\n## Aprobaciones por tier\n\n'+table(['Tier','Roles requeridos'],[(k,', '.join(v) or 'Bloqueado') for k,v in p['lifecycle']['approval_by_tier'].items()])+'\n## Derechos de decisión\n\nEl dueño del activo propone finalidad y autorización de datos; seguridad revisa acceso efectivo; riesgos gestiona riesgo residual; validación independiente adjudica evidencia sin desarrollar el componente evaluado; la autoridad de release decide la liberación. Auditoría revisa con independencia. Las decisiones institucionales requieren identidad, alcance, evidencia y vigencia.\n'
 emit('docs/02-governance/ai-decision-rights-raci.md',d,check)
 d='# Fuentes, metodología y políticas\n'+head+'## Precedencia\n\n'+'\n'.join(f'{i}. {x}' for i,x in enumerate(p['methodology']['priority'],1))+'\n\n'+p['methodology']['note']+'\n\n## Referencias por ámbito\n\n'+table(['Ámbito','Referencias'],[(k,', '.join(v)) for k,v in p['methodology']['references'].items()])+'\n## Fuentes\n\n'+table(['ID','Versión','Fuente','Alcance','Licencia'],[(s['id'],s['version'],s['url'],s['coverage'],s['license']) for s in p['sources']])+'\n## Políticas AX\n\n'+table(['ID','Texto','Origen'],[(x['id'],x['text'],x['origin']) for x in p['policies']])+'\nLos mapeos son temáticos. `official-requirement` requiere disposición verificada; `derived-control` es interpretación operativa; `corporate-policy` exige aprobación; `ax-extension` es propia. Las prácticas/patrones se distinguen de normas certificables.\n'
 emit('docs/03-risk/mapeo-estandares.md',d,check)
 a=p['data_architecture'];d='# Arquitectura, flujos y acceso canónicos\n'+head+'Una regla allow indica elegibilidad declarativa por rol, capa y finalidad, no concede acceso en IAM. Denegar por defecto; aplicar identidad, clasificación, propósito, filas/columnas y autorización efectiva.\n\n'+table(['Zona','Propósito','Origen'],[(k,v['purpose'],v['origin']) for k,v in a['layers'].items()])+'\n## Flujos permitidos (condicionados a autorización y calidad)\n\n'+table(['Origen','Destinos'],[(k,', '.join(v)) for k,v in a['flows'].items()])+'\n## Retención exploratoria por defecto AX\n\n'+table(['Propósito','Días'],a['exploratory_ttl_days'].items())+'\n## Reglas de acceso\n\n'+table(['Rol','Capa','Finalidad','Efecto','Política'],[(v['role'],v['layer'],v['purpose'],v['effect'],v['policy_id']) for v in p['access_rules']])+'\nNo se autoriza una ruta que no figure en esta matriz sin revisión de la política; los agentes productivos no consumen directamente Silver o Gold, solo AI Semantic autorizado. La evaluación del motor no verifica permisos reales.\n'
 emit('docs/04-data-governance/access-matrix.md',d,check)
 generate_profiles(p,emit,table,check)
 # Navigation generated from the documentation, no duplicate editable copies.
 docs=ROOT/'docs'; pages=[]
 for path in sorted(docs.rglob('*.md')):
  if path==docs/'index.md':continue
  rel=path.relative_to(docs).as_posix();title=next((l[2:].strip() for l in path.read_text(encoding='utf-8').splitlines() if l.startswith('# ')),path.stem);group=rel.split('/')[0] if '/' in rel else 'start';pages.append((group,rel,title))
 index='# Arquitectura de gobierno de datos e IA\n\nFramework canónico de políticas, controles y conocimiento para equipos de datos, IA y arquitectura. Una sola rama, dos perfiles de delivery. Versión de conocimiento '+VERSION+'; reglas ejecutables '+p['version']+'. La base es candidata hasta aprobación.\n\n'
 nav=[{'Inicio':'index.md'}]
 for group in ['start',*GROUPS]:
  rows=[(rel,title) for g,rel,title in pages if g==group]
  if not rows:continue
  label=GROUPS.get(group,'Guía de inicio');index+='## '+label+'\n\n'+'\n'.join(f'- [{title}]({rel})' for rel,title in rows)+'\n\n';nav.append({label:[{title:rel} for rel,title in rows]})
 emit('docs/index.md',index,check)
 # JSON is valid YAML; avoid a dependency for generation.
 cfg={'site_name':'Arquitectura de gobierno de datos e IA','site_description':'Framework y conocimiento AX','repo_url':SOURCE,'docs_dir':'docs','theme':{'name':'material','language':'es','features':['navigation.sections','content.code.copy']},'markdown_extensions':['admonition',{'pymdownx.superfences':{'custom_fences':[{'name':'mermaid','class':'mermaid','format':'!!python/name:pymdownx.superfences.fence_code_format'}]}}], 'nav':nav,'strict':True}
 # Material recognizes standard Mermaid fences through custom formatter with YAML tag.
 y=json.dumps(cfg,ensure_ascii=False,indent=2).replace('"!!python/name:pymdownx.superfences.fence_code_format"','!!python/name:pymdownx.superfences.fence_code_format')
 # Flow-style YAML supports tagged null scalar in mapping, but use a simpler plain YAML header.
 header='site_name: Arquitectura de gobierno de datos e IA\nsite_description: Framework y conocimiento AX\nrepo_url: '+SOURCE+'\ndocs_dir: docs\nstrict: true\ntheme:\n  name: material\n  language: es\n  features:\n    - navigation.sections\n    - content.code.copy\nmarkdown_extensions:\n  - admonition\n  - pymdownx.superfences:\n      custom_fences:\n        - name: mermaid\n          class: mermaid\n          format: !!python/name:pymdownx.superfences.fence_code_format\nnav:\n'
 for item in nav:
  for label,value in item.items():
   if isinstance(value,str):header+='  - '+j(label)+': '+j(value)+'\n'
   else:
    header+='  - '+j(label)+':\n'
    for row in value:
     for title,rel in row.items():header+='      - '+j(title)+': '+j(rel)+'\n'
 emit('mkdocs.yml',header,check)
 files=[]
 for path in sorted(docs.rglob('*.md')):
  data=path.read_bytes();rel=path.relative_to(ROOT).as_posix();title=next((l[2:].strip() for l in data.decode().splitlines() if l.startswith('# ')),path.stem)
  files.append({'path':rel,'title':title,'topic':rel.split('/')[1] if rel.count('/')>1 else 'overview','sha256':hashlib.sha256(data).hexdigest(),'size':len(data)})
 manifest={'schema_version':1,'source':SOURCE,'version':VERSION,'framework_id':p['id'],'framework_version':p['version'],'framework_hash':h,'documents':files}
 emit('knowledge-manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2),check)
 return manifest

def validate_links():
 for path in (ROOT/'docs').rglob('*.md'):
  # only local Markdown links (not code examples or external URLs)
  for link in re.findall(r'\]\(([^)\s]+\.md)(?:#[^)]*)?\)',path.read_text(encoding='utf-8')):
   if '://' in link:continue
   if not (path.parent/link).is_file():raise ValueError(f'Enlace inválido: {path.relative_to(ROOT)} -> {link}')

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');parser.add_argument('--out',type=Path,help='ZIP solo conocimiento (manifest y Markdown)');a=parser.parse_args();m=generate(a.check);validate_links()
 if a.out:
  with zipfile.ZipFile(a.out,'x',zipfile.ZIP_DEFLATED) as z:
   for name in ['knowledge-manifest.json',*[d['path'] for d in m['documents']]]:z.write(ROOT/name,name)
 print(f"Conocimiento {m['version']}: {len(m['documents'])} documentos; framework {m['framework_hash']}")
if __name__=='__main__':main()
