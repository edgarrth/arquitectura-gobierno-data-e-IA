# Drift, estabilidad y reentrenamiento

Diferenciar drift de datos (cambio en distribución de inputs), concept drift (cambio de relación entre inputs y resultado) y degradación medida. Cambios de proveedor, documentos o configuración también pueden degradar sistemas generativos. No tratar un único indicador como prueba de concept drift.

PSI es una medida posible para comparar distribuciones por intervalos, con manejo explícito de proporciones cero: suma de (p_actual − p_ref) × ln(p_actual / p_ref). Conservar bins, tamaño de muestra, referencia y sensibilidad. KS, divergencias o medidas de tarea son alternativas según datos. No adoptar umbrales universales de PSI.

| Evento | Tratamiento |
|---|---|
| Cambio en distribución de comercios | Analizar segmentos, estacionalidad y calidad |
| Recall disminuye con labels maduros | Revisar objetivo, población, calibración y costo |
| Feature cambia de definición | Bloquear promoción hasta validar compatibilidad |
| Modelo remoto cambia | Repetir benchmark y casos adversariales |

El reentrenamiento es una decisión gobernada, no una liberación automática. Registrar trigger, versión de datos, protocolo, validación independiente si aplica, comparación con modelo vigente y nueva decisión. Ante un incumplimiento urgente, activar fallback o suspensión autorizada. Mantener evidencias necesarias fuera del espacio exploratorio temporal.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
