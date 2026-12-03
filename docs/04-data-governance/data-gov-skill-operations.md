# Correspondencia de la metodología con ax-data-gov

El repositorio [arquitectura-gobierno-data-e-IA](https://github.com/edgarrth/arquitectura-gobierno-data-e-IA) es la fuente única de conocimiento metodológico (datos e IA) y del baseline canónico. [agent-skills](https://github.com/edgarrth/agent-skills) implementa la automatización, contratos de entrada/salida, CLI, reportes, ejemplos ejecutables y configuraciones. Esta tabla es guía de selección de operaciones, no una duplicación de sus contratos. Los comandos se ejecutan desde la copia instalada de `ax-data-gov`; consultar `ax_cli.py --menu`, la documentación de la skill y `--help`. No descargar conocimiento por defecto.

| Capacidad | Conocimiento fuente | Operaciones locales | Trabajo humano/plataforma restante |
|---|---|---|---|
| Estrategia y gobierno | [estrategia](data-governance-strategy.md) | `framework plan`, `policy`, `pack` | mandato, priorización, asignación y aprobación |
| Onboarding | [onboarding](data-onboarding.md) | `init`, `db discover`, `data-onboarding`, `catalog`, `registry` | discovery no cubierto, contexto, revisión, catálogo empresarial |
| Dominio, glosario y CDE | [dominios](data-domains.md), [metadatos](dataset-registry.md) | `data-onboarding`, `catalog` | aprobar términos, vínculos y CDE; no un motor de glosario |
| Clasificación, privacidad y acceso | [protección](data-policy-for-ai.md), [privacidad](pii-protection-standard.md), [acceso](access-matrix.md) | `classification`, `access`, `data-authorization` | evaluación legal, enforcement, pruebas de permisos |
| Contratos y productos | [contratos](data-products-contracts.md) | `data-contract`, `data-product`, `validate-standard` | acuerdos, esquema oficial autorizado, publicación y compatibilidad |
| DQ | [calidad](data-quality-framework.md), [remediación](quality-remediation.md) | `profile`, `quality`, `quality-weighted`, `evidence` | SLO, umbrales, reglas externas y gestión de incidencias |
| Linaje/impacto | [linaje](data-lineage-standard.md) | `lineage`, `dependency-impact`, `impact` | captura plataforma y cobertura no declarada |
| Certificación/publicación | [certificación](data-certification.md) | `controls`, `data-certify`, `gate`, `approve`, `exceptions`, `data-authorization` | autoridad, certificación y publicación efectiva |
| MDM/RDM | [maestros](master-reference-data.md) | `data-onboarding`, `quality`, `lineage`, `evidence` | matching, stewardship y distribución maestra en plataforma |
| Retención y ciclo de vida | [retención](data-retention-lifecycle.md), [perfiles](data-lifecycle-profiles.md) | `exploratory-check`, `dependency-impact`, `evidence`, `framework plan` | archivo, hold, revocación, retiro y disposición |
| Indicadores y seguimiento | [KPIs](data-governance-kpis.md) | `catalog`, `quality`, `compliance`, `report` | consolidación, observabilidad, escalamiento y decisiones |
| AI Semantic / Exploratory | [semantic](../12-reference-architecture/ai-semantic.md), [exploratory](../12-reference-architecture/exploratory.md) | `semantic-check`, `semantic-context`, `exploratory-check`, `data-authorization` | permisos efectivos, vistas, TTL y aislamiento |
| IA y agentes | [modelos](../05-model-governance/model-lifecycle.md), [evaluación](../06-genai-agent-governance/llm-evaluation-standard.md) | `ai-onboarding`, `ai-risk`, `ai-controls`, `ai-evaluation`, `ai-gates`, `ai-monitoring`, `release-pack` | ejecución real, evaluación semántica, validación y aprobación |

## Límites claros

La skill genera candidatos ODCS/ODPS (subconjuntos) y valida contra esquemas oficiales autorizados importados; no acredita conformidad oficial sin ellos. CSV y SQLite se soportan localmente; PostgreSQL requiere conector opcional y validación real. No instala catálogo, MDM, herramientas de calidad ni enforcement, no ejecuta la IA evaluada ni opera un servicio permanente. Evidencia externa requiere autorización, revisión, fuente y hash. `data-certify` no certifica y `approve` no autentica al firmante. No utilizar `ai-retirement` para retirar un dataset. La cobertura metodológica incluye actividades humanas y de plataforma que no tienen por qué ser un nuevo comando.

## Resolver una tarea

1. Determinar ámbito, activo y perfil. Desde la instalación de ax-data-gov, ejecutar `python3 scripts/ax_cli.py llm-wiki search --domain ax-governance --query "<tema>"`. Elegir un resultado y abrir el pasaje exacto con `python3 scripts/ax_cli.py llm-wiki show --id "<id>" --revision "<revision>" --locator "<locator>"`, sustituyendo los tres valores por los de ese resultado. Citar el ID del documento, la revisión, el localizador y la huella SHA-256.
2. Obtener `framework plan --input caso.json` y leer el pack efectivo. El plan y la guía no sustituyen al reglamento corporativo ni a las obligaciones aplicables.
3. Ejecutar únicamente operaciones locales disponibles y autorizadas; documentar qué se requiere de especialistas, plataforma o terceros. En un expediente usar la versión congelada del pack y revisar vigencia de evidencia. Conservar brechas explícitas.
4. Mantener un solo registro por activo/versión y referencias a los artefactos pertinentes. No crear informes o templates sin uso.

## Sincronización

Modificar metodología en este repositorio; versionar, regenerar manifest y ejecutar pruebas. Luego sincronizar Markdown declarado al monorepo con `tools/sync_governance_knowledge.py`. El ensamblador incluye la copia íntegra en `knowledge/governance/` de cada skill consumidora. Cambios de reglas requieren distribución coordinada del framework, no importarlos como documentos; actualizaciones de usuario de conocimiento son candidatos explícitamente autorizados. No editar el snapshot como fuente ni activar configuraciones en silencio.
