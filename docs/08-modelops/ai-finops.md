# Costos de datos e IA (FinOps)

El costo total incluye ingesta, almacenamiento, queries, entrenamiento, inferencia, recuperación, herramientas, evaluación, observabilidad, revisión humana y operación. Atribuir consumo por solución, ambiente, propósito y unidad útil. `ax-finops` calcula escenarios; este framework define qué costo observar y quién revisa desviaciones.

| Unidad | Ejemplo |
|---|---|
| Costo por transacción analizada | costo elegible / transacciones analizadas |
| Costo por respuesta correcta | costo total / respuestas correctas verificadas |
| Costo de entrenamiento | cómputo + datos + evaluación |
| Costo de consultas SQL | bytes/tiempo facturado + infraestructura |

Ejemplo: comparar recuperación selectiva de metadatos con cargar catálogo completo; medir tokens, latencia, costo y calidad con el mismo dataset, sin estimar ahorro sin benchmark. Limitar presupuesto, tamaño de contexto y llamadas; no degradar seguridad ni eliminar controles críticos para ahorrar. Exploratory tiene TTL para evitar costos y datos acumulados sin propósito. Usar moneda, periodo y tasas de precios verificables.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
