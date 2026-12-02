# ModelOps, LLMOps y Agentes en operación

ModelOps gestiona artefactos y ciclo operativo; LLMOps amplía a prompts, evaluación semántica, RAG, proveedores y costos; los agentes añaden herramientas, memoria, orquestación y supervisión. Reutilizar pipeline y registro; no crear tres expedientes paralelos.

```mermaid
flowchart LR
  C[Código / configuración] --> T[Build y pruebas]
  D[Datos y versiones] --> T
  T --> E[Evaluación y evidencias]
  E --> G[Gate y revisión]
  G --> O[Operación autorizada]
  O --> M[Monitoreo]
  M --> I[Incidente / cambio]
  I --> C
```

Medir versiones desplegadas, errores, latencia, calidad, tool outcomes, autorización, costos y fallbacks según caso. Los artefactos de entrenamiento y serving tienen rutas y permisos separados; no depender de Exploratory en producción. El registro permite reproducir el alcance de una evaluación. Cambios de índice, modelo, prompt o herramienta pueden exigir repetir controles. Los planes son candidatos hasta que la plataforma los implemente y pruebe.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
