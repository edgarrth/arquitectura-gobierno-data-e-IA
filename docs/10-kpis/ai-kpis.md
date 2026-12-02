# Indicadores de gobierno y calidad

Mantener dimensiones separadas: calidad, cobertura, cumplimiento de controles, elegibilidad de release, riesgo, madurez, valor y costos. Cada indicador define universo, denominador, ventana y faltantes. Un promedio no oculta un control crítico ni convierte una evaluación incompleta en cumplimiento.

| KPI | Fórmula / interpretación |
|---|---|
| Calidad simple | checks aprobados / checks medidos |
| Cobertura de calidad | checks medidos / checks elegibles |
| Calidad ácida | filas sin fallas / filas evaluadas con cobertura completa |
| Cumplimiento de controles | controles con evidencia PASS / controles aplicables evaluados, mostrar faltantes |
| Soluciones elegibles | soluciones elegibles para revisión / universo evaluado |
| Activos sin responsable | conteo y proporción del inventario |
| Exploratory vencidos | conteo de activos con TTL vencido, no prueba de eliminación |
| Semántica sin autorización | activos con autorización faltante/vencida |

Métricas técnicas y gates se consultan por ID. Para calidad ponderada usar misma metodología y pesos aprobados; no promediar calificaciones de madurez con tasas de calidad. Mostrar denominador cero como sin determinar. Presentar indicadores por dominio y capa con drill-down a evidencia. Los cálculos consolidados son AX, no fórmulas oficiales de DAMA o DCAM.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.

## Indicadores específicos de datos

Ver [indicadores operativos de gobierno de datos](../04-data-governance/data-governance-kpis.md) para catálogo, CDE, calidad, frescura, linaje, contratos y certificación.
