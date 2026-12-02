# Identidades, secretos y llaves

Usar un gestor de secretos o identidad de workload; nunca incluir credenciales en prompts, configs JSON de gobierno, logs ni ejemplos. Las herramientas tienen credenciales y alcance mínimos, separados por ambiente, servicio y propósito. Aplicar rotación, revocación, auditoría y controles de acceso a los secretos.

Ejemplo: el agente de pagos obtiene identidad de lectura limitada a vistas semánticas; no recibe el password de la base. El gateway valida identidad del usuario, filtros y finalidad, y conserva evidencia de la autorización. Las consultas de prueba verifican denegación de escritura y acceso fuera de vistas permitidas. Las claves de proveedores LLM se suministran por entorno/gestor de secretos, no desde la ficha IA. Ante fuga, revocar, rotar, investigar exposición y probar recuperación.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
