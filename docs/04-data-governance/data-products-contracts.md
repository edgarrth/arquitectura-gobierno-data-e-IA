# Productos y contratos de datos

Un producto de datos es un activo orientado a un consumidor y propósito con owner, interfaz, calidad y operación. Un contrato de datos explicita el acuerdo sobre esquema, semántica, compatibilidad, disponibilidad, calidad y responsabilidades. ODPS y ODCS son especificaciones de intercambio; los borradores de la skill cubren un subconjunto y no equivalen a validación completa contra el schema oficial.

| Aspecto | Ejemplo `merchant_daily_kpis` |
|---|---|
| Propósito | Indicadores oficiales por comercio y día |
| Granularidad | Una fila por comercio, día y moneda |
| Clave | merchant_id, transaction_date, currency |
| Calidad | Clave no nula/única, aprobadas ≤ intentos |
| SLO | Hora de actualización aprobada por productor y consumidor |
| Acceso | Finalidad analytics y reporting, filtros por comercio |
| Compatibilidad | Cambios de semántica o esquema requieren análisis de impacto |

Registrar contrato si existe interfaz de consumo, producto cuando realmente se ofrece como tal. No exigir un contrato separado para cada tabla interna de tránsito. Pruebas contractuales y reconciliación son evidencia de publicación. Certificación Gold es decisión institucional, no certificación ISO.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
