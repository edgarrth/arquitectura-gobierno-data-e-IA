# Incidencias de calidad y remediación

Una incidencia referencia activo, regla, resultado, severidad, población afectada, impacto y responsable. No confundir una infracción con una incidencia independiente por cada fila.

| Etapa | Resultado |
|---|---|
| Detectar | Resultado con regla y evidencia |
| Clasificar | Criticidad, alcance, afectados y dependencias |
| Contener | Aislamiento, suspensión de consumo o fallback autorizado |
| Investigar | Causa raíz y cambios recientes |
| Remediar | Acción, owner y plazo aprobado |
| Verificar | Reejecutar regla con cobertura y comparar |
| Cerrar | Decisión del responsable y evidencia |

Ejemplo: importación de pagos contiene estados fuera del catálogo. Se separan a Quarantine, se registra causa y no se publican en Gold ni AI Semantic. El equipo corrige el mapeo y reprocesa hacia Silver con nueva validación. Si el KPI se vio afectado, se registra el periodo y se rectifica el resultado. No editar resultados originales para aparentar cumplimiento.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
