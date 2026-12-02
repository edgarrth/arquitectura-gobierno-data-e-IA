# Registro de sistemas, modelos y componentes

La AI System Card identifica finalidad, contexto, owner, usuarios, autonomía, fuentes, dependencias, límites, tier y versiones. Un modelo es un componente; no es necesario repetir toda la ficha por cada prompt, herramienta o embedding. Mantener un único registro con relaciones.

| Componente | Metadatos a conservar cuando aplica |
|---|---|
| Modelo | ID, proveedor, versión, entrenamiento o licencia, límites |
| Dataset / feature | ID, snapshot, fórmula, fuente, calidad, partición |
| Prompt | ID, versión, hash, pruebas y rollback |
| Herramienta | Operaciones, argumentos, permiso, efectos, timeout |
| Memoria | Propósito, aislamiento, retención, campos permitidos |
| RAG | Fuentes, fragmentos, índice, embedding y versión |
| Orquestación / guardrail | Flujo, condiciones, límites, revisión humana |

Estados operativos de ejemplo: candidato, validado, liberado, suspendido, retirado. Estos son estados del registro y no reemplazan el gate ni los estados del motor de evidencias. El registro de una versión nueva no hereda aprobaciones automáticamente. Para una API de modelos adquiridos conservar versión o identificador verificable del proveedor, configuración, fecha de evaluación y evidencia de cambios. Los datos de consumo no se duplican en el registro.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
