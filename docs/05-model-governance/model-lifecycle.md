# Ciclo de vida de modelos y soluciones IA

El ciclo aplica tanto a modelos propios como adquiridos, con evidencia proporcional a la finalidad y al tier. Las etapas canónicas son intake, design, validation, release, operation y retirement. No hay un circuito de aprobación separado para ML y otro para agentes: cambian los controles aplicables.

| Etapa | Resultado útil | Evidencia de ejemplo |
|---|---|---|
| Intake | Ficha, dueño, finalidad, contexto | Inventario y caso de uso |
| Design | Datos, arquitectura, estrategia de validación | Dataset, features, ADR y protocolo |
| Validation | Resultados reproducibles y riesgos tratados | Pruebas, comparación con baseline, revisión |
| Release | Gate, decisión autorizada y rollback | AI Release Pack |
| Operation | SLO, calidad, drift, incidentes | Monitoreo y tickets de remediación |
| Retirement | Cese de consumo y retención controlada | Dependencias retiradas y evidencia |

Ejemplo: un modelo de cobranza se entrena con snapshots versionados, se valida temporalmente fuera de la muestra de entrenamiento, se compara con reglas actuales, se libera bajo decisión autorizada y se monitoriza cuando llegan resultados reales. Antes de retirar, identificar consumidores, revocar permisos, preservar evidencias según retención y verificar sustitución. Un cambio de features, proveedor, prompt o permiso puede requerir nueva validación. No convertir el retiro en borrado automático de evidencias.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
