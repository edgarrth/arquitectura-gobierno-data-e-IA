# Guardrails y controles de ejecución

Un guardrail es una medida de protección concreta, no una garantía de seguridad total. Clasificar controles preventivos, detectivos y correctivos; aplicarlos en la solución y registrar evidencia en gobierno.

| Superficie | Protección | Caso de prueba |
|---|---|---|
| Entrada | Validar formato, datos sensibles, instrucciones hostiles | Solicitud con inyección |
| Recuperación | Fuentes y permisos, vigencia | Documento no autorizado |
| Herramienta | Esquema, identidad, autorización, límites | Acción fuera de scope |
| Salida | Contrato, DLP, grounding y calidad | Respuesta con dato restringido |
| Operación | Rate limit, timeout, presupuesto, detención | Bucle o fallo de proveedor |
| Corrección | Fallback, bloqueo o HITL | Evidencia insuficiente |

La salida de un detector semántico puede tener falsos positivos/negativos; calibrar y probar con casos reales autorizados. El control de acceso a fondos, datos o infraestructura debe ser determinístico y externo al LLM. No confiar en filtros de palabras para seguridad. `ax-security-kit` y `ax-audit-code` aportan evidencias; `ax-data-gov` evalúa su aplicabilidad y suficiencia declarada.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
