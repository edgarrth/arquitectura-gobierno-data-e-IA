# Equidad y evaluación de sesgos

La evaluación depende del contexto, usuarios, consecuencias y datos legalmente disponibles. El control aplicable es AI-014; no todos los modelos requieren las mismas métricas. Identificar segmentos afectados, representatividad, errores diferenciales y posibles proxies. Evaluar también impactos del proceso humano posterior al modelo.

| Medida | Interpretación y límite |
|---|---|
| Diferencia de tasas de selección | Detecta disparidades; no demuestra por sí sola discriminación |
| TPR / FPR por grupo | Compara tipos de error con labels adecuados |
| Calibración por grupo | Compara probabilidad estimada y resultados |
| Cobertura y tamaño de muestra | Evita conclusiones con segmentos insuficientes |

Ejemplo de crédito: comparar errores y calibración con ventanas y segmentos pertinentes, investigar variables proxy, documentar impacto y mitigaciones; revisar base legal antes de utilizar atributos sensibles. Los umbrales se aprueban por caso; no se adopta una razón fija como prueba universal de justicia. Si hay conflicto entre métricas, documentar el criterio elegido según el daño y el marco aplicable. Registrar evidencia y revisión independiente cuando corresponda.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
