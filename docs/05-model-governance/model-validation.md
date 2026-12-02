# Validación de modelos y criterios de liberación

El protocolo define tarea, dataset de evaluación independiente, baseline, métricas, alcance, unidad, tamaño de muestra, tolerancias aprobadas, evidencia y revisión. Separar desempeño predictivo, robustez, seguridad, equidad y operación. El release gate no se sustituye por un promedio de métricas.

| Tarea | Métricas o pruebas relevantes |
|---|---|
| Clasificación | Precision, recall, F1, PR-AUC según prevalencia y costo del error |
| Regresión | MAE/RMSE, residuos y comparación con baseline |
| Clustering | Silhouette y validación de utilidad/estabilidad |
| Series temporales | Backtesting cronológico, MASE, baseline naive, sin leakage |
| RL | Reward con restricciones, episodios, estabilidad, violaciones |
| Redes neuronales | Métricas de tarea, pruebas de robustez y reproducibilidad |

La skill utiliza IDs del catálogo compartido de métricas; no todo método mencionado tiene cálculo local. Los resultados externos requieren protocolo y evidencia. Para fraude, conservar recall junto con falsos positivos y pérdidas, medir por ventanas representativas y confirmar labels maduros. AI-007 y controles MET-G aplicables se verifican según pack. La aprobación humana exige controles y umbrales aprobados, evidencia actual y roles requeridos por tier. Incluir hallazgos, riesgos residuales y limitaciones en el AI Release Pack; no producir otra plantilla de validación obligatoria.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
