# Gobierno de RAG y conocimiento autorizado

Solo indexar fuentes gobernadas con autorización, clasificación, owner, vigencia, versión y hash. La ingesta aplica minimización, permisos, calidad de extracción y trazabilidad de fragmentos. Mantener correspondencia entre documento, chunk, versión, embedding e índice. Un documento retirado deja de ser recuperable y su caché se invalida.

| Etapa | Control verificable |
|---|---|
| Selección | Fuente autorizada y propósito compatible |
| Ingesta | Clasificación, extracción, limpieza, minimización |
| Indexación | Versión, hash, embedding y filtros |
| Recuperación | Permisos por identidad, dominio y versión activa |
| Respuesta | Citas, grounding y abstención/escalamiento |
| Cambio | Reindexar, eliminar versión vencida, probar regresión |

Ejemplo: políticas de chargeback y manual de reclamos se recuperan solo en la versión vigente y para usuarios autorizados. Si dos fuentes se contradicen, aplicar precedencia y escalar a su owner, no elegir por similitud. Evaluar recall@K sobre relevancia etiquetada, Faithfulness, Groundedness y Answer Relevancy con protocolos explícitos. Context Precision/Recall semánticos no son automáticamente Precision@K/Recall@K. Los juicios semánticos requieren evaluador y evidencia, no matching textual. No hardcodear umbrales de un ejemplo antiguo.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
