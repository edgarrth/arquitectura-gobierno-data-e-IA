# Explicabilidad y transparencia

Explicar finalidad, factores relevantes, limitaciones y vías de revisión para la audiencia adecuada. Una explicación plausible no es necesariamente fiel al modelo. Validar estabilidad y pertinencia y evitar publicar datos sensibles o reglas explotables de fraude. Para decisiones que afecten a personas, verificar obligaciones aplicables y derechos de revisión.

| Solución | Evidencia de explicación |
|---|---|
| Scorecard | Factores, puntos y reason codes validados |
| Árboles y boosting | Importancia, SHAP u otras atribuciones contextualizadas |
| Redes neuronales | Métodos apropiados a la tarea, con limitaciones |
| RAG | Documentos y versiones que sustentan afirmaciones |
| Agente | Herramientas invocadas, decisión externa y aprobación; no exigir razonamiento privado |

Ejemplo: ante una recomendación de revisión crediticia, comunicar factores sustentados y canal de revisión, sin inventar motivos. Validar el significado de reason codes contra features reales. La importancia de variables no demuestra causalidad. Para modelos generativos distinguir trazabilidad de fuentes de explicabilidad interna. Aplicar AI-014 según contexto, sin tabla de obligatoriedad paralela por tier.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
