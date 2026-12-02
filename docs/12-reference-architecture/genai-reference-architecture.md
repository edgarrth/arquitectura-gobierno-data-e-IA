# Arquitectura GenAI, RAG y agentes

```mermaid
flowchart LR
  DOC[Fuentes documentales gobernadas] --> ING[Extracción y autorización]
  ING --> IDX[Índice versionado]
  USER[Usuario] --> APP[Orquestador]
  APP --> RET[Recuperación filtrada]
  IDX --> RET
  RET --> APP
  APP --> LLM[LLM autorizado]
  APP --> TOOL[Tool gateway]
  TOOL --> SEM[AI Semantic / APIs permitidas]
  APP --> OBS[Evaluación y observabilidad]
```

El índice es derivado de fuentes gobernadas y conserva vínculo con documento, versión, clasificación y permisos. La recuperación filtra por identidad y versión activa; la respuesta cita evidencia o escala. La memoria tiene alcance y retención propios. El tool gateway separa propuesta de ejecución y exige HITL cuando aplica. No registrar prompts completos con datos restringidos sin necesidad/autorización. Probar inyección indirecta, aislamiento, resultados incorrectos, errores de herramienta, permisos y recuperación. El presupuesto limita tokens, llamadas, herramientas y tiempo. El runtime no puede usar Bronze o Exploratory como fuentes productivas.

Ejemplo: agente de chargebacks consulta política vigente por recuperación filtrada, lee un caso autorizado vía API, propone respuesta y escala si falta evidencia. No realiza reembolso por texto de un documento. El cambio de índice o prompt requiere validar alcance y repetir pruebas según política. Los almacenes de conocimiento pueden ser vectoriales, SQL o búsqueda híbrida según necesidad; no son obligatorios todos.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
