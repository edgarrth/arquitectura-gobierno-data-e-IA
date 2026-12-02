# Gobierno de prompts y configuración

Tratar prompts productivos como componentes versionados, con owner, finalidad, modelo/configuración asociada, entradas permitidas, hash, tests y estrategia de reversión. Los prompts de sistema, tarea, recuperación y evaluación pueden tener políticas distintas; no almacenar secretos ni datos sensibles reales.

| Prueba | Evidencia |
|---|---|
| Contrato de salida | JSON parseable, JSON Schema y restricciones de contenido |
| Robustez | Instrucciones maliciosas en usuario o documentos |
| Grounding | Respuesta sustentada o abstención ante falta de fuente |
| Regresión | Mismo dataset y protocolo entre versiones |
| Autorización | El sistema externo bloquea acciones no permitidas |

Ejemplo: el asistente de chargebacks propone una respuesta al ejecutivo usando políticas vigentes; si no hay fuente suficiente, escala. No inventa plazos ni solicita datos de tarjeta innecesarios. El límite real de acceso lo impone el gateway. Al modificar prompt, repetir controles aplicables y registrar resultado bajo nueva versión. No usar un umbral de “confianza del LLM” arbitrario como autorización. Ver AI-013, AI-017 y MET-G-012.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
