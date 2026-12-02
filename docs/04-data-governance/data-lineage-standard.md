# Linaje y análisis de impacto

Mantener linaje de sistemas fuente a Bronze, Silver, Gold, AI Semantic, entrenamiento y resultados. Vincular IDs, versión de esquema, transformaciones, ejecución, dependencias y propietario. OpenLineage aporta una especificación técnica de eventos; su uso no es obligatorio ni sustituye linaje de negocio.

```mermaid
flowchart LR
  S[Switch de pagos] --> B[Bronze]
  B --> SL[Silver transacciones]
  SL --> G[Gold KPI]
  SL --> SEM[AI Semantic]
  G --> SEM
  SEM --> A[Agente SQL]
  SL --> E[Exploratory]
  E --> M[Modelo candidato]
```

| Cambio | Impacto que investigar |
|---|---|
| Cambio de columna o tipo | Contratos, vistas, consultas generadas |
| Definición de KPI | Gold, métricas semánticas y reportes |
| Pérdida de autorización o calidad | Publicaciones semánticas y agentes |
| Transformación de feature | Entrenamiento, inferencia y validación |
| Documento sustituido | Índices RAG, respuestas y caché |

El motor local `dependency_impact` identifica dependientes registrados transitivamente; no descubre dependencias no declaradas. Completar linaje en plataforma, revisar impacto y repetir pruebas antes de publicar. Para RAG vincular documento, versión, fragmento, embedding, índice y respuesta sin registrar datos sensibles innecesarios.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
