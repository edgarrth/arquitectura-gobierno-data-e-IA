# Monitoreo y señales de degradación

El monitoreo observa operación técnica, calidad de datos, desempeño de modelo, seguridad, costos y efectos de negocio. Definir población, periodo, origen de señal, owner, regla de escalamiento y evidencia. Distinguir umbral de liberación de warning y crítico operativo; el pack de release no define automáticamente los umbrales de alertas.

| Señal | Ejemplo | Acción a considerar |
|---|---|---|
| Datos | Frescura, nulos, distribución | Contener o revisar fuentes |
| Modelo | Error, calibración, drift | Evaluar impacto y labels |
| RAG | Fuente vencida, grounding | Suspender fuente, reindexar, reevaluar |
| Agente | Tool failures, acciones rechazadas | Revisar permisos, límites, fallback |
| Operación | Latencia, disponibilidad, costo | Escalar y remediar según SLO |

Una alerta no es por sí sola una decisión de rollback. El runbook define autoridad y medida. Si no hay labels actuales, reportar que el desempeño aún no es evaluable en lugar de sustituirlo por una métrica proxy. Registrar incidentes y tendencias con denominadores. La skill produce planes/resultados; el monitoreo continuo corresponde a plataforma.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
