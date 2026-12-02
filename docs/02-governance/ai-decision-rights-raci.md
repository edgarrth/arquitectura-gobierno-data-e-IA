# Roles y derechos de decisión

> Generado desde `framework/framework.json` (v1.0.1); hash `1ac311ba45508cee6b2711e4aad759bf0799be6d1f72dd249cb306eb9c58854e`. Pack candidato: no implica aprobación ni certificación. No editar tablas manualmente.

Modelo operativo federado recomendado. Los roles son identificadores operativos AX derivados de referencias reconocidas; la organización asigna personas y delegaciones. No usar la skill como aprobador. Separar validación independiente y ejecución cuando corresponda.

| ID | Responsabilidad | Origen |
|---|---|---|
| data-owner | Define finalidad, criticidad y autoriza publicación y uso de datos. | derived-control |
| data-steward | Define glosario y reglas de calidad; gestiona incidencias. | derived-control |
| data-custodian | Opera almacenamiento, seguridad, retención y recuperación. | derived-control |
| data-governance-lead | Coordina gobierno federado, estándares y seguimiento. | derived-control |
| data-product-owner | Gestiona contratos, consumidores y SLO de producto. | derived-control |
| data-engineer | Implementa y mantiene pipelines autorizados. | derived-control |
| data-analyst | Consulta datos autorizados según finalidad. | derived-control |
| data-scientist | Experimenta en zonas autorizadas. | derived-control |
| ml-engineer | Implementa entrenamiento, serving y reproducibilidad. | derived-control |
| ai-system-owner | Responsable de finalidad, riesgo y operación de IA. | derived-control |
| risk-owner | Trata riesgos y escala decisiones. | derived-control |
| independent-validator | Valida resultados sin desarrollar el componente evaluado. | derived-control |
| security-owner | Valida permisos, amenazas y protección. | derived-control |
| release-approver | Autoridad de liberación institucional; no la skill. | derived-control |
| auditor | Revisa evidencia con alcance aprobado. | derived-control |
| bi-service | Identidad técnica BI productivo. | derived-control |
| production-agent | Identidad técnica del canal semántico productivo. | derived-control |
| experimental-agent | Identidad técnica experimental restringida. | derived-control |

## Aprobaciones por tier

| Tier | Roles requeridos |
|---|---|
| T0 | Bloqueado |
| T1 | independent-validator, risk-owner, release-approver |
| T2 | security-owner, risk-owner, release-approver |
| T3 | ai-system-owner, release-approver |
| T4 | ai-system-owner, release-approver |

## Derechos de decisión

El dueño del activo propone finalidad y autorización de datos; seguridad revisa acceso efectivo; riesgos gestiona riesgo residual; validación independiente adjudica evidencia sin desarrollar el componente evaluado; la autoridad de release decide la liberación. Auditoría revisa con independencia. Las decisiones institucionales requieren identidad, alcance, evidencia y vigencia.
