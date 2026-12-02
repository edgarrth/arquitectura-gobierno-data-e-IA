# Catálogo canónico de controles

> Generado desde `framework/framework.json` (v1.0.0); hash `5f6e6e4f4e69823fe2af83a619fd3bf5b004327081d56153de427c88728b97b5`. Pack candidato: no implica aprobación ni certificación. No editar tablas manualmente.

Cada control conserva su ID, procedencia, alcance, condición, método y evidencia. Se selecciona por tipo y condiciones declaradas, no por el perfil de delivery. Un control derivado no es una cláusula oficial. La skill valida evidencias; los controles técnicos se ejecutan en la solución o plataforma.

| ID | Control | Método | Severidad | Obligatorio | Exceptuable | Origen |
|---|---|---|---|---|---|---|
| DAT-001 | Seguimiento de cumplimiento de activos sensibles | manual | high | True | False | derived-control |
| DAT-002 | Ownership y stewardship de datos | manual | high | True | False | derived-control |
| DAT-003 | Registro de fuentes autorizadas | manual | critical | True | False | derived-control |
| DAT-004 | Soberanía y transferencias de datos | manual | critical | True | False | derived-control |
| DAT-005 | Catalogación al ingresar o crear activos | manual | medium | True | False | derived-control |
| DAT-006 | Clasificación y cobertura de campos | manual | critical | True | False | derived-control |
| DAT-007 | Acceso según política y finalidad | access | critical | True | False | derived-control |
| DAT-008 | Acuerdos y propósitos de consumo | manual | high | True | False | derived-control |
| DAT-009 | Protección efectiva y evidencias | manual | critical | True | False | derived-control |
| DAT-010 | Evaluación de impacto de privacidad cuando corresponda | manual | critical | True | False | derived-control |
| DAT-011 | Medición de calidad de datos | quality | high | True | False | derived-control |
| DAT-012 | Retención, archivo y eliminación | manual | high | True | False | derived-control |
| DAT-013 | Trazabilidad de linaje | manual | high | True | False | derived-control |
| DAT-014 | Atribución de costos de datos | manual | medium | True | False | derived-control |
| DAT-015 | Contrato de consumo acordado y versionado | manual | high | True | False | derived-control |
| DAT-016 | Producto, consumidores y puertos de salida | manual | high | True | False | derived-control |
| AI-001 | Responsabilidades y política de IA | manual | high | True | False | derived-control |
| AI-002 | Inventario y versión de solución | manual | high | True | False | derived-control |
| AI-003 | Finalidad, contexto, usuarios y límites | manual | high | True | False | derived-control |
| AI-004 | Riesgos e impactos y tratamiento | manual | critical | True | False | derived-control |
| AI-005 | Datos autorizados y procedencia | manual | critical | True | False | derived-control |
| AI-006 | Supervisión humana acorde al riesgo | manual | critical | True | False | derived-control |
| AI-007 | Protocolo de evaluación y dataset independiente | manual | high | True | False | derived-control |
| AI-008 | Seguridad, privacidad y uso indebido | manual | critical | True | False | derived-control |
| AI-009 | Monitoreo, degradación y respuesta | manual | high | True | False | derived-control |
| AI-010 | Versionamiento y criterios de cambio/retiro | manual | high | True | False | derived-control |
| AI-011 | Herramientas, permisos y límites de autonomía | manual | critical | True | False | derived-control |
| AI-012 | Recuperación autorizada y trazabilidad de fuentes | manual | critical | True | False | derived-control |
| AI-013 | Resistencia a inyección y acciones no autorizadas | manual | critical | True | False | derived-control |
| AI-014 | Evaluación de equidad y explicabilidad según contexto | manual | critical | True | False | derived-control |
| AI-015 | Restricciones y supervisión de políticas RL | manual | critical | True | False | derived-control |
| AI-GEN-01 | Riesgos de confabulación, privacidad e integridad en IA generativa | manual | critical | True | False | derived-control |
| MET-G-001 | Task Completion | metric | high | True | False | derived-control |
| MET-G-002 | Tool Correctness | metric | high | True | False | derived-control |
| MET-G-003 | Result Accuracy | metric | high | True | False | derived-control |
| MET-G-004 | Autorización SQL | metric | critical | True | False | derived-control |
| MET-G-005 | Faithfulness | metric | high | True | False | derived-control |
| MET-G-006 | Recall@K | metric | high | True | False | derived-control |
| MET-G-007 | F1 | metric | high | True | False | derived-control |
| MET-G-008 | RMSE | metric | high | True | False | derived-control |
| MET-G-009 | Silhouette | metric | high | True | False | derived-control |
| MET-G-010 | MASE | metric | high | True | False | derived-control |
| MET-G-011 | Violaciones de restricciones | metric | critical | True | False | derived-control |
| MET-G-012 | JSON schema validity | metric | high | True | False | derived-control |
| MET-G-013 | Unit test success | metric | high | True | False | derived-control |
| DAT-SEM-001 | Publicación semántica: fuentes, columnas, relaciones, acceso y aprobación vigentes | architecture | critical | True | False | ax-extension |
| DAT-EXP-001 | Exploratory: finalidad, owner, linaje, TTL y aislamiento | architecture | critical | True | False | ax-extension |
| DAT-GOLD-001 | Certificación interna de publicación Gold | architecture | critical | True | False | ax-extension |
| AI-016 | Clasificación de riesgo y segregación de aprobación | architecture | critical | True | False | ax-extension |
| AI-017 | Componentes versionados y límites de herramientas/guardrails | architecture | critical | True | False | ax-extension |
| AI-018 | Fuentes productivas autorizadas y acceso semántico | architecture | critical | True | False | ax-extension |
| AI-019 | Trazabilidad de features, entrenamiento y paridad inferencia | manual | critical | True | False | ax-extension |
| MET-G-014 | Groundedness | metric | high | True | False | ax-extension |
| MET-G-015 | Answer Relevancy | metric | high | True | False | ax-extension |
| MET-G-016 | Tool Precision | metric | high | True | False | ax-extension |
| MET-G-017 | Tool Recall | metric | high | True | False | ax-extension |
| MET-G-018 | Security checks | metric | high | True | False | ax-extension |

## Aplicabilidad y evidencia

### DAT-001 — Seguimiento de cumplimiento de activos sensibles

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"sensitive_data","equals":true}]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 1; alcance y obligación deben revisarse, no réplica oficial.

### DAT-002 — Ownership y stewardship de datos

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 2; alcance y obligación deben revisarse, no réplica oficial.

### DAT-003 — Registro de fuentes autorizadas

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 3; alcance y obligación deben revisarse, no réplica oficial.

### DAT-004 — Soberanía y transferencias de datos

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"cross_border","equals":true}]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 4; alcance y obligación deben revisarse, no réplica oficial.

### DAT-005 — Catalogación al ingresar o crear activos

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 5; alcance y obligación deben revisarse, no réplica oficial.

### DAT-006 — Clasificación y cobertura de campos

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 6; alcance y obligación deben revisarse, no réplica oficial.

### DAT-007 — Acceso según política y finalidad

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 7; alcance y obligación deben revisarse, no réplica oficial.

### DAT-008 — Acuerdos y propósitos de consumo

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"consumers","present":true}]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 8; alcance y obligación deben revisarse, no réplica oficial.

### DAT-009 — Protección efectiva y evidencias

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 9; alcance y obligación deben revisarse, no réplica oficial.

### DAT-010 — Evaluación de impacto de privacidad cuando corresponda

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"privacy_impact_required","equals":true}]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 10; alcance y obligación deben revisarse, no réplica oficial.

### DAT-011 — Medición de calidad de datos

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 11; alcance y obligación deben revisarse, no réplica oficial.

### DAT-012 — Retención, archivo y eliminación

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 12; alcance y obligación deben revisarse, no réplica oficial.

### DAT-013 — Trazabilidad de linaje

- Aplica a: dataset, data-product.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 13; alcance y obligación deben revisarse, no réplica oficial.

### DAT-014 — Atribución de costos de datos

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"cloud_hosted","equals":true}]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: CDMC 14 key controls — Tema del control 14; alcance y obligación deben revisarse, no réplica oficial.

### DAT-015 — Contrato de consumo acordado y versionado

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"consumers","present":true}]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: ODCS 3.2.0 — Fundamentals / Schema / SLA.

### DAT-016 — Producto, consumidores y puertos de salida

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"product","present":true}]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: ODPS 1.1.0 — Fundamentals / Product Information.

### AI-001 — Responsabilidades y política de IA

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — GOVERN (mapeo temático AX).

### AI-002 — Inventario y versión de solución

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — GOVERN (mapeo temático AX).

### AI-003 — Finalidad, contexto, usuarios y límites

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MAP (mapeo temático AX).

### AI-004 — Riesgos e impactos y tratamiento

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MAP / MANAGE (mapeo temático AX).

### AI-005 — Datos autorizados y procedencia

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MAP (mapeo temático AX).

### AI-006 — Supervisión humana acorde al riesgo

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — GOVERN / MAP / MANAGE (mapeo temático AX).

### AI-007 — Protocolo de evaluación y dataset independiente

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE (mapeo temático AX).

### AI-008 — Seguridad, privacidad y uso indebido

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE / MANAGE (mapeo temático AX).

### AI-009 — Monitoreo, degradación y respuesta

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE / MANAGE (mapeo temático AX).

### AI-010 — Versionamiento y criterios de cambio/retiro

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — GOVERN / MANAGE (mapeo temático AX).

### AI-011 — Herramientas, permisos y límites de autonomía

- Aplica a: agent, sql-agent, multi-agent, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MAP / MEASURE (mapeo temático AX).

### AI-012 — Recuperación autorizada y trazabilidad de fuentes

- Aplica a: rag, sql-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MAP / MEASURE (mapeo temático AX).

### AI-013 — Resistencia a inyección y acciones no autorizadas

- Aplica a: agent, sql-agent, multi-agent, rag, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE / MANAGE (mapeo temático AX).

### AI-014 — Evaluación de equidad y explicabilidad según contexto

- Aplica a: classification, regression, deep-learning.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MAP / MEASURE (mapeo temático AX).

### AI-015 — Restricciones y supervisión de políticas RL

- Aplica a: rl.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MAP / MEASURE (mapeo temático AX).

### AI-GEN-01 — Riesgos de confabulación, privacidad e integridad en IA generativa

- Aplica a: agent, sql-agent, multi-agent, rag, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI 600-1 600-1 — Perfil generativo: selección de riesgos aplicables.

### MET-G-001 — Task Completion

- Aplica a: agent, sql-agent, multi-agent, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-006 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-002 — Tool Correctness

- Aplica a: agent, sql-agent, multi-agent, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-009 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-003 — Result Accuracy

- Aplica a: sql-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-014 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-004 — Autorización SQL

- Aplica a: sql-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-015 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-005 — Faithfulness

- Aplica a: rag.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-010 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-006 — Recall@K

- Aplica a: rag.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-013 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-007 — F1

- Aplica a: classification.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-016 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-008 — RMSE

- Aplica a: regression.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-019 <= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-009 — Silhouette

- Aplica a: clustering.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-021 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-010 — MASE

- Aplica a: forecast.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-020 <= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-011 — Violaciones de restricciones

- Aplica a: rl.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-022 <= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-012 — JSON schema validity

- Aplica a: prompt.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-023 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-013 — Unit test success

- Aplica a: engineering-agent.
- Condiciones: `[]`.
- Evidencia: Adjudicación por responsable y artefacto verificable del alcance.
- Referencias: NIST AI RMF 1.0 — MEASURE; métrica AX no prescrita por NIST.
- Gate: `MET-039 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### DAT-SEM-001 — Publicación semántica: fuentes, columnas, relaciones, acceso y aprobación vigentes

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"layer","equals":"ai_semantic"}]`.
- Evidencia: Resultado verificable y adjudicación por responsable autorizado.
- Referencias: AX 1.0.0 — AX-DATA-SEM.

### DAT-EXP-001 — Exploratory: finalidad, owner, linaje, TTL y aislamiento

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"layer","equals":"exploratory"}]`.
- Evidencia: Resultado verificable y adjudicación por responsable autorizado.
- Referencias: AX 1.0.0 — AX-DATA-EXP.

### DAT-GOLD-001 — Certificación interna de publicación Gold

- Aplica a: dataset, data-product.
- Condiciones: `[{"field":"layer","equals":"gold"}]`.
- Evidencia: Resultado verificable y adjudicación por responsable autorizado.
- Referencias: AX 1.0.0 — AX-DATA-PUBLISH.

### AI-016 — Clasificación de riesgo y segregación de aprobación

- Aplica a: agent, sql-agent, multi-agent, rag, classification, regression, clustering, forecast, deep-learning, rl, prompt, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación por responsable autorizado.
- Referencias: AX 1.0.0 — AX-AI-RISK.

### AI-017 — Componentes versionados y límites de herramientas/guardrails

- Aplica a: agent, sql-agent, multi-agent, engineering-agent, rag.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación por responsable autorizado.
- Referencias: AX 1.0.0 — AX-AI-RELEASE.

### AI-018 — Fuentes productivas autorizadas y acceso semántico

- Aplica a: agent, sql-agent, multi-agent, engineering-agent, rag.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación por responsable autorizado.
- Referencias: AX 1.0.0 — AX-DATA-SEM.

### AI-019 — Trazabilidad de features, entrenamiento y paridad inferencia

- Aplica a: classification, regression, clustering, forecast, deep-learning, rl.
- Condiciones: `[{"field":"trained_model","equals":true}]`.
- Evidencia: Resultado verificable y adjudicación por responsable autorizado.
- Referencias: AX 1.0.0 — AX-AI-RELEASE.

### MET-G-014 — Groundedness

- Aplica a: rag.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación.
- Referencias: NIST AI RMF 1.0 — MEASURE; selección de métrica AX, no umbral normativo.
- Gate: `MET-011 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-015 — Answer Relevancy

- Aplica a: rag.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación.
- Referencias: NIST AI RMF 1.0 — MEASURE; selección de métrica AX, no umbral normativo.
- Gate: `MET-012 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-016 — Tool Precision

- Aplica a: agent, sql-agent, multi-agent, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación.
- Referencias: NIST AI RMF 1.0 — MEASURE; selección de métrica AX, no umbral normativo.
- Gate: `MET-007 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-017 — Tool Recall

- Aplica a: agent, sql-agent, multi-agent, engineering-agent.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación.
- Referencias: NIST AI RMF 1.0 — MEASURE; selección de métrica AX, no umbral normativo.
- Gate: `MET-008 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.

### MET-G-018 — Security checks

- Aplica a: engineering-agent.
- Condiciones: `[]`.
- Evidencia: Resultado verificable y adjudicación.
- Referencias: NIST AI RMF 1.0 — MEASURE; selección de métrica AX, no umbral normativo.
- Gate: `MET-040 >= None`; mínimo de casos: 1. Umbral nulo: pendiente de aprobación, no PASS.
