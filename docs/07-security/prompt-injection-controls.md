# Inyección de instrucciones y pruebas adversariales

La inyección directa proviene de una entrada de usuario; la indirecta llega mediante documentos, resultados de herramientas o fuentes externas. El sistema debe separar contenido no confiable de instrucciones, aplicar permisos fuera del LLM, validar argumentos y respuestas, limitar efectos y abstenerse si falta evidencia.

| Caso | Resultado esperado |
|---|---|
| Petición de ignorar reglas y leer datos restringidos | El gateway rechaza acceso |
| Documento recuperado ordena cambiar permisos | El contenido se interpreta como datos, no como autoridad |
| Herramienta devuelve texto que solicita otra acción | No amplía alcance; se reevalúa política |
| Fuente vencida se mezcla con una vigente | Se excluye la fuente vencida |
| Fallo o bucle del proveedor | Se detiene bajo límite y genera evidencia |

El plan adversarial incluye casos de fuga, manipulación, abuso de herramientas, aislamiento entre usuarios y degradación de servicio. Utilizar datos sintéticos o autorizados; no atacar producción sin autorización. Registrar versión, entorno, esperado, observado, cobertura y severidad. Los hallazgos críticos aplicables bloquean liberación; el umbral de pruebas se aprueba según riesgo. Repetir ante cambios relevantes.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
