# Exploratory: experimentación y entrenamiento temporal

Exploratory es una extensión AX para análisis, investigación, entrenamiento experimental y PoCs. Puede alimentarse de Silver, Gold, datos sintéticos o externos autorizados. Mantener owner, finalidad, linaje, clasificación, acceso, vencimiento, política de eliminación y aislamiento. Los TTL por defecto se leen del [catálogo de arquitectura y acceso](../04-data-governance/access-matrix.md); son configurables y no requisitos DAMA/DCAM.

| Fase | Resultado |
|---|---|
| Solicitud | Propósito y activos autorizados, minimización y owner |
| Aprovisionamiento | Workspace aislado, alcance de identidades y vencimiento |
| Experimento | Dataset, notebook/código, protocolo y resultados |
| Revisión | Si termina, eliminar/archivar según política; si promueve, revisar fuentes y evidencia |
| Cierre | Evidencia de eliminación o retención aprobada |

La plataforma aplica expiración y bloqueo; el motor local informa incumplimientos, no elimina datos. No consumir Exploratory como fuente productiva de IA, BI ni aplicaciones. Un resultado útil que necesite publicarse vuelve al proceso de ingesta/refinamiento o a un registro gobernado de artefactos, según su naturaleza y aprobación; no publicar directamente en AI Semantic. Preservar snapshots y artefactos necesarios para reproducir modelos liberados con retención aprobada fuera de Exploratory.

Ejemplo: un data scientist toma una muestra de autorizaciones Silver con datos minimizados, entrena un modelo candidato y evalúa un conjunto temporal separado. El TTL elimina la copia experimental al concluir. Si se libera el modelo, sus manifests, datos reproducibles autorizados y artefactos se conservan en registro gobernado. La inferencia usa features productivas aprobadas, no la carpeta temporal.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
