# Arquitectura, flujos y acceso canónicos

> Generado desde `framework/framework.json` (v1.0.0); hash `5f6e6e4f4e69823fe2af83a619fd3bf5b004327081d56153de427c88728b97b5`. Pack candidato: no implica aprobación ni certificación. No editar tablas manualmente.

Una regla allow indica elegibilidad declarativa por rol, capa y finalidad, no concede acceso en IAM. Denegar por defecto; aplicar identidad, clasificación, propósito, filas/columnas y autorización efectiva.

| Zona | Propósito | Origen |
|---|---|---|
| bronze | Ingesta fiel, reprocesamiento | industry-practice |
| silver | Detalle validado, estandarizado | industry-practice |
| gold | Productos y definiciones de negocio certificados internamente | industry-practice |
| quarantine | Rechazo y remediación, sin consumo analítico | ax-extension |
| ai_semantic | Capa principalmente lógica, metadatos, vistas, relaciones y métricas autorizadas | ax-extension |
| exploratory | Análisis, entrenamiento experimental y PoC temporales | ax-extension |

## Flujos permitidos (condicionados a autorización y calidad)

| Origen | Destinos |
|---|---|
| source | bronze |
| bronze | silver, quarantine |
| silver | gold, quarantine, ai_semantic, exploratory |
| gold | ai_semantic, exploratory |
| quarantine | silver |
| governed_documents | ai_semantic |
| authorized_external | exploratory |
| synthetic | exploratory |

## Retención exploratoria por defecto AX

| Propósito | Días |
|---|---|
| poc | 30 |
| analysis | 30 |
| training | 90 |
| research | 90 |

## Reglas de acceso

| Rol | Capa | Finalidad | Efecto | Política |
|---|---|---|---|---|
| data-engineer | bronze | ingestion | allow | AX-DATA-ACCESS |
| data-engineer | bronze | reprocessing | allow | AX-DATA-ACCESS |
| data-engineer | silver | engineering | allow | AX-DATA-ACCESS |
| data-engineer | gold | engineering | allow | AX-DATA-ACCESS |
| data-engineer | quarantine | remediation | allow | AX-DATA-ACCESS |
| data-steward | silver | quality | allow | AX-DATA-ACCESS |
| data-steward | gold | quality | allow | AX-DATA-ACCESS |
| data-steward | quarantine | remediation | allow | AX-DATA-ACCESS |
| data-steward | ai_semantic | metadata-review | allow | AX-DATA-ACCESS |
| data-custodian | bronze | operation | allow | AX-DATA-ACCESS |
| data-custodian | silver | operation | allow | AX-DATA-ACCESS |
| data-custodian | gold | operation | allow | AX-DATA-ACCESS |
| data-custodian | quarantine | remediation | allow | AX-DATA-ACCESS |
| data-custodian | ai_semantic | operation | allow | AX-DATA-ACCESS |
| data-custodian | exploratory | operation | allow | AX-DATA-ACCESS |
| data-analyst | silver | analysis | allow | AX-DATA-ACCESS |
| data-analyst | gold | analytics | allow | AX-DATA-ACCESS |
| data-analyst | gold | analysis | allow | AX-DATA-ACCESS |
| data-analyst | exploratory | analysis | allow | AX-DATA-ACCESS |
| data-analyst | ai_semantic | analytics | allow | AX-DATA-ACCESS |
| data-scientist | silver | analysis | allow | AX-DATA-ACCESS |
| data-scientist | gold | analysis | allow | AX-DATA-ACCESS |
| data-scientist | exploratory | analysis | allow | AX-DATA-ACCESS |
| data-scientist | exploratory | training | allow | AX-DATA-ACCESS |
| data-scientist | exploratory | research | allow | AX-DATA-ACCESS |
| data-scientist | exploratory | poc | allow | AX-DATA-ACCESS |
| ml-engineer | silver | engineering | allow | AX-DATA-ACCESS |
| ml-engineer | gold | engineering | allow | AX-DATA-ACCESS |
| ml-engineer | exploratory | training | allow | AX-DATA-ACCESS |
| ml-engineer | exploratory | poc | allow | AX-DATA-ACCESS |
| bi-service | gold | reporting | allow | AX-DATA-ACCESS |
| production-agent | ai_semantic | analytics | allow | AX-DATA-ACCESS |
| production-agent | ai_semantic | retrieval | allow | AX-DATA-ACCESS |
| experimental-agent | exploratory | poc | allow | AX-DATA-ACCESS |
| experimental-agent | exploratory | analysis | allow | AX-DATA-ACCESS |
| experimental-agent | ai_semantic | analytics | allow | AX-DATA-ACCESS |
| experimental-agent | ai_semantic | retrieval | allow | AX-DATA-ACCESS |
| auditor | bronze | audit | allow | AX-DATA-ACCESS |
| auditor | silver | audit | allow | AX-DATA-ACCESS |
| auditor | gold | audit | allow | AX-DATA-ACCESS |
| auditor | quarantine | audit | allow | AX-DATA-ACCESS |
| auditor | ai_semantic | audit | allow | AX-DATA-ACCESS |
| auditor | exploratory | audit | allow | AX-DATA-ACCESS |
| production-agent | bronze | * | deny | AX-DATA-SEM |
| production-agent | silver | * | deny | AX-DATA-SEM |
| production-agent | gold | * | deny | AX-DATA-SEM |
| production-agent | quarantine | * | deny | AX-DATA-SEM |
| production-agent | exploratory | * | deny | AX-DATA-SEM |

No se autoriza una ruta que no figure en esta matriz sin revisión de la política; los agentes productivos no consumen directamente Silver o Gold, solo AI Semantic autorizado. La evaluación del motor no verifica permisos reales.
