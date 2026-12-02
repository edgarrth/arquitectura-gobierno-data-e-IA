# Evaluación de LLM, RAG, SQL y agentes

El dataset de evaluación contiene casos nominales, negativos, adversariales y límites con resultados esperados, permisos y referencias. Versionar dataset, modelo, prompt, herramientas y evaluadores. Separar la medida de calidad del gate y del umbral de monitoreo.

| Tipo | Métricas prioritarias / evidencias |
|---|---|
| RAG | Faithfulness, Groundedness, Answer Relevancy, Recall@K |
| SQL | Result Accuracy, autorización SQL, consultas y resultados de referencia |
| Agentes | Task Completion, Tool Correctness, Tool Precision/Recall, acciones no autorizadas |
| Prompts | JSON Schema validity, formato, restricciones de contenido |
| Ingeniería | Éxito de pruebas unitarias, evidencia de seguridad y cobertura según caso |

Ejemplo: pregunta de pagos por comercio. Se compara el resultado con SQL de referencia bajo la misma identidad, filtros y snapshot, no únicamente similitud de texto SQL. Evaluar consulta de columna no permitida, join inválido y fuente sin autorización. El catálogo de métricas compartido es la fuente de IDs y definiciones computables; la lista anterior es de selección, no un conjunto de nuevos IDs. Las métricas no disponibles localmente pueden registrarse como evidencia externa validada. No sustituir un juicio semántico por coincidencias de palabras. Los controles MET-G y sus umbrales candidatos se consultan en el catálogo; ningún umbral nulo se convierte en PASS.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
