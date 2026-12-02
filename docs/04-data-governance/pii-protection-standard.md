# Privacidad y protección de datos sensibles

Minimizar datos al propósito, proteger identidades y validar base legal, transferencias, retención y derechos aplicables. Identificar campos sensibles, permisos de filas/columnas, cifrado, mascarado y tokenización cuando correspondan. Pseudonimización no es anonimización automática.

| Superficie | Control |
|---|---|
| Ingesta | Clasificar y limitar captura |
| Silver/Gold | Acceso por finalidad y controles de filas/columnas |
| AI Semantic | Exponer solo columnas autorizadas, identidad delegada, solo lectura |
| Exploratory | Segregación, minimización, TTL y borrado verificable |
| LLM externo | Revisar contrato, residencia, uso de datos y DLP |
| Logs | Identificadores mínimos, redacción, permisos y retención |

Nunca registrar contraseñas, credenciales, CVV o secretos en prompts ni evidencias. Ejemplo de reclamo: utilizar un identificador tokenizado y resumen necesario, no PAN completo ni identidad real. Probar fuga de datos en entrada, salida, caché, traces, herramientas y errores. La evaluación de privacidad corresponde al rol autorizado, no a la skill.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
