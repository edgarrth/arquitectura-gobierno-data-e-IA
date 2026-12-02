# Seguridad de sistemas IA

ISO/IEC 27001 orienta la gestión de seguridad; OWASP GenAI y NIST AI RMF complementan amenazas específicas. Evaluar superficie de aplicación, datos, proveedor, modelo, herramientas, identidad, infraestructura y cadena de suministro. Los controles de seguridad de la solución no se ejecutan por consultar este repositorio.

| Frontera | Validación |
|---|---|
| Usuario/API | Autenticación, autorización y rate limit |
| Datos | Acceso por propósito, filas/columnas y cifrado |
| LLM/proveedor | Contrato, tratamiento de datos y endpoint autorizado |
| Herramientas | Scope de ejecución, credenciales mínimas, aislamiento |
| Pipeline | Dependencias, firma/procedencia cuando aplica, secretos y pruebas |
| Logs | Redacción, acceso, retención y trazabilidad |

Ejemplo: un agente SQL que solicita información de otro comercio debe ser bloqueado por la política del motor aun si el LLM genera una consulta aparentemente válida. Probar con identidades diferentes. Reusar evidencia de `ax-security-kit` y `ax-audit-code`; no declarar cumplimiento por existencia de una configuración sin prueba efectiva.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
