# Roadmap de implementación en 90 días

Plan de referencia AX, inspirado en la guía Agile original, ajustable al tamaño y criticidad de la organización. No representa una duración prescrita por un estándar.

| Semanas | Objetivo | Criterio de salida |
|---|---|---|
| 1–2 | Mandato, inventario y roles | Owners asignados, pack revisado, casos identificados |
| 3–4 | Clasificar riesgos y datos críticos | Tier con contexto completo, flujos y controles aplicables |
| 5–6 | Primer producto de datos y caso IA | Contrato/registro, reglas de calidad y expediente inicial |
| 7–8 | Integrar gobierno al delivery | Pruebas, CI, evidencias y gate sin aprobación automática |
| 9–10 | Operación | Monitoreo, escalamiento, TTL y rollback probados |
| 11–12 | Auditoría y mejora | Brechas priorizadas, dashboard con cobertura y plan siguiente |

## Primer piloto recomendado
Agente SQL de indicadores de pagos. Publicar Silver de detalle y Gold de KPI autorizado hacia AI Semantic. Registrar una zona exploratoria de datos sintéticos. Probar una consulta permitida, una columna no permitida y una fuente vencida. Comparar resultados con SQL de referencia. El ejemplo integrado ilustra cómo hacerlo sin sistemas externos.

## Definition of Ready / Done
Antes de comenzar: finalidad, owner, fuentes preliminares, contexto de riesgo y criterio de éxito. Antes de liberar: controles aplicables, umbrales aprobados, pruebas de seguridad y calidad, monitoreo, plan de reversión y decisión humana según tier. El trabajo de datos que no usa IA sigue sus criterios de publicación.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
