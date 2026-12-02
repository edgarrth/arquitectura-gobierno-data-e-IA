# Dashboard de gobierno y seguimiento

Un dashboard debe apoyar decisiones de responsables, no mostrar muchos indicadores sin acción. Una vista ejecutiva contiene cartera por tier, exposición residual, cobertura de controles/calidad, casos bloqueados y acciones. Una vista de dominio contiene activos críticos, linaje, incidentes, fuentes semánticas y expiración. Una vista técnica contiene resultados por versión, métrica, evaluación y controles.

| Audiencia | Decisión que soporta |
|---|---|
| Dirección | Priorizar inversión y exposición crítica |
| Gobierno/Riesgos | Escalar brechas y excepciones |
| Owners y stewards | Remediar calidad y autorización |
| Squads/Operación | Corregir validación, drift y fallos |
| Auditoría | Verificar evidencia y cobertura |

Ejemplo ilustrativo: 90/100 checks correctos y 80/100 activos con evidencia; no reportar “85% de gobierno”. Mostrar 90% calidad de checks y 80% cobertura de activos, más controles críticos y faltantes. El reporte se genera bajo demanda desde `ax-data-gov`; los datos editados en Excel/HTML no cambian resultados registrados. Enlazar iniciativas de remediación a estrategia y seguimiento, sin duplicar cálculos.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
