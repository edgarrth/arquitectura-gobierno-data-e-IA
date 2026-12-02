# Gestión de riesgo de modelos (MRM)

El MRM considera error de modelo, uso fuera de alcance, datos defectuosos, supuestos inválidos y degradación. No solo aplica a ML: modelos de terceros y componentes generativos requieren una evaluación proporcional. Cuando una entidad está sujeta a requisitos prudenciales específicos debe verificar su aplicabilidad, no adoptar automáticamente normativa extranjera.

| Revisión | Evidencia esperada |
|---|---|
| Diseño y supuestos | Objetivo, definición de salida, supuestos y límites |
| Datos y features | Origen, calidad, particiones, paridad entrenamiento/inferencia |
| Desempeño | Métricas por población, intervalos/variabilidad y benchmark |
| Validación independiente | Reproducción o contraste, hallazgos y decisión del validador |
| Uso efectivo | Restricciones, intervención humana y trazabilidad |
| Monitoreo | Calidad, estabilidad, desempeño con labels maduros y fallbacks |

No reutilizar una validación de una versión para otra sin análisis de impacto. T1 requiere validador independiente. Model Owner técnico no se autoaprueba. Los registros de modelo y validación forman parte del AI Release Pack.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
