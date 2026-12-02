# Riesgos específicos de GenAI y agentes

| Riesgo | Escenario pagos | Tratamiento y evidencia |
|---|---|---|
| Confabulación | Política de devolución inventada | Grounding, pruebas de respuesta sin fuente |
| Inyección directa/indirecta | Documento intenta cambiar instrucciones | Separar datos e instrucciones, policy engine y pruebas adversariales |
| Fuga de datos | Exposición de identificadores o datos de otro cliente | DLP, mínimo privilegio y pruebas de aislamiento |
| Exceso de agencia | Herramienta ejecuta reembolso no autorizado | Scope, límites, HITL y evidencia de bloqueo |
| Recuperación obsoleta | Política reemplazada sigue en índice | Versiones activas, invalidación y controles de recuperación |
| Dependencia de tercero | Modelo remoto cambia comportamiento | Contrato, versión, evaluaciones y fallback |
| Costos/DoS | Bucle de herramientas | Límites y terminación controlada |

Referencias: NIST AI 600-1 y OWASP GenAI/LLM Top 10 como guía temática, no como certificación. La valoración usa la misma matriz de riesgos; los controles se seleccionan por tipo y aplicabilidad. No existe un score GenAI alternativo. Ver [agentes](../06-genai-agent-governance/agent-governance.md) y [seguridad](../07-security/ai-security-standard.md).

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
