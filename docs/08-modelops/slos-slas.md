# SLO, SLA y presupuesto de error

Un SLI mide un comportamiento, un SLO fija su objetivo interno y un SLA documenta compromisos contractuales cuando existen. Definir alcance, ventana, exclusiones y medición. Ejemplos: latencia p95 por endpoint, tasa de solicitudes correctas, frescura de producto Gold, disponibilidad de vistas, tiempo de respuesta de herramienta. Un SLO técnico no equivale a un gate de calidad del modelo.

Si disponibilidad objetivo = 99.9% en 30 días y todas las horas son elegibles, presupuesto de error = 0.1% de 43,200 minutos = 43.2 minutos (ejemplo aritmético, no default). Medir consumo de presupuesto con su ventana y política. Revisar prioridades de delivery cuando se agota, sin automatizar suspensión no autorizada. Definir también límites de inferencia y fallback para dependencias externas. Los objetivos son acuerdos corporativos o contractuales aprobados, no números oficiales de NIST o ISO.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
