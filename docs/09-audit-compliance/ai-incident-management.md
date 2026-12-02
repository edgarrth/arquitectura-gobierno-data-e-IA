# Incidentes de datos e IA y runbook

Un incidente puede afectar calidad, disponibilidad, privacidad, seguridad, resultados, acciones de agentes o derechos de personas. Definir severidad operativa según impacto y alcance; no confundir severidad del incidente con tier de solución. Los plazos legales de notificación deben verificarse según jurisdicción.

| Etapa | Acción |
|---|---|
| Detectar | Registrar alerta, identidad de activo, hora y evidencia |
| Contener | Suspender fuente, herramienta o versión; activar fallback autorizado |
| Evaluar | Impacto, afectados, exposición, obligaciones y responsable |
| Corregir | Causa raíz, mitigación y cambios de configuración/código |
| Recuperar | Pruebas, nuevo gate cuando aplique y decisión autorizada |
| Aprender | Postmortem, acciones preventivas y seguimiento |

Ejemplo: un RAG recupera una política derogada. Suspender la fuente/índice, identificar respuestas afectadas, invalidar caché, verificar documentos vigentes, repetir evaluación y decidir retorno. Si hubo exposición, activar procedimiento de seguridad/privacidad correspondiente. Preservar logs minimizados, versiones y decisiones. No destruir evidencia para restaurar servicio. Ver controles AI-009 y AI-010.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
