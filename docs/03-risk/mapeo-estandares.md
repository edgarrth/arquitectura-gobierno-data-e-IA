# Fuentes, metodología y políticas

> Generado desde `framework/framework.json` (v1.0.1); hash `1ac311ba45508cee6b2711e4aad759bf0799be6d1f72dd249cb306eb9c58854e`. Pack candidato: no implica aprobación ni certificación. No editar tablas manualmente.

## Precedencia

1. applicable-law
2. binding-contract-and-approved-policy
3. applicable-international-standard
4. recognized-framework
5. industry-practice
6. ax-extension

La precedencia se aplica por alcance. No reproduce cláusulas ni instrumentos licenciados. PREC no es un framework paralelo. NIST AI RMF 1.0 es guía voluntaria; revisar futuras ediciones.

## Referencias por ámbito

| Ámbito | Referencias |
|---|---|
| governance-data | iso-38505-1, dama |
| maturity | dcam |
| cloud-data-controls | cdmc |
| data-quality | iso-25012 |
| ai-management | iso-42001 |
| risk | iso-31000, iso-23894, nist-ai-rmf |
| security | iso-27001, owasp-llm |
| technical-interchange | odcs, odps, openlineage |

## Fuentes

| ID | Versión | Fuente | Alcance | Licencia |
|---|---|---|---|---|
| odcs | 3.2.0 | https://bitol-io.github.io/open-data-contract-standard/v3.2.0/ | subset draft fields; official schema not bundled | Apache-2.0 |
| odps | 1.1.0 | https://bitol-io.github.io/open-data-product-standard/v1.1.0/ | subset draft fields; official schema not bundled | Apache-2.0 |
| openlineage | spec (version via event) | https://openlineage.io/docs/spec/ | event subset importer; not full schema | Apache-2.0 |
| nist-ai-rmf | 1.0 | https://airc.nist.gov/airmf-resources/playbook/ | four functions, thematic derived controls | public guidance |
| nist-genai | 600-1 | https://doi.org/10.6028/NIST.AI.600-1 | thematic reference | public guidance |
| cdmc | 14 key controls | https://edmcouncil.org/frameworks/cdmc/14-key-controls/ | 14 thematic areas, derived controls | authorized internal use; check terms |
| dcam | v3 | https://edmcouncil.org/frameworks/dcam/ | reference only; authorized material required | licensed |
| dama | DMBOK | https://dama.org/ | reference only | licensed |
| iso-38505-1 | 2026 | https://www.iso.org/standard/87195.html | reference only; no clause mapping | licensed |
| iso-25012 | 2008 | https://www.iso.org/standard/35736.html | reference only | licensed |
| iso-42001 | 2023 | https://www.iso.org/standard/42001 | reference only; no clause mapping | licensed |
| iso-23894 | 2023 | https://www.iso.org/standard/77304.html | reference only; no clause mapping | licensed |
| iso-27001 | 2022 | https://www.iso.org/standard/27001 | reference only | licensed |
| iso-27701 | authorized edition | https://www.iso.org/ | reference only; verify edition | licensed |
| owasp-llm | 2025 | https://genai.owasp.org/llm-top-10/ | thematic reference | check terms |
| mitre-aimm | reference | https://aimaturitymodel.mitre.org/ | maturity remains in ax-assessment | check terms |
| iso-31000 | 2018 | https://www.iso.org/iso-31000-risk-management.html | referencia temática | licensed |
| medallion | pattern | https://docs.databricks.com/aws/en/lakehouse/medallion | Bronze/Silver/Gold; patrón, no norma | public documentation |
| ax | 1.0.0 | https://github.com/edgarrth/arquitectura-gobierno-data-e-IA | extensiones propias, candidatas | original AX |

## Políticas AX

| ID | Texto | Origen |
|---|---|---|
| AX-DATA-ACCESS | Acceso mínimo privilegio, finalidad, identidad y clasificación; autorización efectiva en plataforma. | ax-extension |
| AX-DATA-SEM | Silver y Gold aprobados para IA; documentos gobernados con aprobación. Vistas de solo lectura, metadatos y joins aprobados, KPI oficial preferir Gold, bloquear orígenes no permitidos. | ax-extension |
| AX-DATA-EXP | Exploratory temporal con owner, finalidad, linaje y vencimiento; sin consumo productivo. Preservar artefactos reproducibles de modelos productivos en registro gobernado. | ax-extension |
| AX-AI-RISK | Clasificación por impacto y autonomía, escalamiento obligatorio y tratamiento del riesgo residual; no aprobación automática. | ax-extension |
| AX-AI-RELEASE | Release condicionado a controles, métricas, revisión y aprobaciones; perfiles no alteran controles. | ax-extension |
| AX-DATA-DQ | Calidad según reglas, cobertura y criticidad; ninguna agregación oculta controles críticos. | ax-extension |
| AX-DATA-PUBLISH | Gold requiere certificación interna vigente para publicación. No equivale a certificación de norma. | ax-extension |

Los mapeos son temáticos. `official-requirement` requiere disposición verificada; `derived-control` es interpretación operativa; `corporate-policy` exige aprobación; `ax-extension` es propia. Las prácticas/patrones se distinguen de normas certificables.
