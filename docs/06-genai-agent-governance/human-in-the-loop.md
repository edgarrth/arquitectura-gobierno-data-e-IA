# Supervisión humana y segregación de funciones

HITL es un control de gobierno cuando el humano tiene autoridad, información suficiente, independencia cuando corresponde y capacidad real de aceptar, rechazar o detener una acción. No es una pregunta de confirmación sin contexto. El control AI-006 y la clasificación de riesgo orientan su necesidad; AI-016 verifica segregación de aprobación.

| Punto de intervención | Información mínima |
|---|---|
| Revisión de recomendación | Finalidad, evidencia, límites e impacto |
| Aprobación de herramienta | Operación exacta, argumentos, identidad, efectos y expiración |
| Release | Pack, versión de solución, controles, hallazgos y roles |
| Incidente | Alcance, evidencias, medida de contención y recuperación |

El motor de ejecución valida la aprobación y su vigencia, liga la decisión al hash del alcance, evita autoaprobación cuando se exige independencia y evita doble ejecución. Cambios en entrada, versión o permiso requieren revisar. Registrar quién decidió, cuándo, por qué y qué se autorizó; no confundir registro local con firma autenticada. Medir tiempo de revisión, tasa de intervención, acciones bloqueadas y errores de supervisión. El kill switch y la recuperación deben probarse para acciones con impacto.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
