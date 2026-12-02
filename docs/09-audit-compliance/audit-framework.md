# Auditoría de gobierno de datos e IA

Auditoría evalúa diseño y efectividad de controles con alcance y criterio explícitos. Distinguir requisito oficial verificado, control derivado, política aprobada y extensión AX. No emitir una conclusión de conformidad normativa a partir de un mapping temático.

| Paso | Resultado |
|---|---|
| Planificar | Activos, versiones, riesgos, criterios y muestra |
| Seleccionar controles | Catálogo canónico y aplicabilidad |
| Obtener evidencia | Fuente, hash, alcance, método, fecha y revisor |
| Evaluar | Resultado, limitaciones y hallazgos |
| Comunicar | Impacto, severidad, responsable y plazo |
| Seguimiento | Evidencia de remediación y decisión de cierre |

Ejemplo: auditar agente SQL que afirma solo leer AI Semantic. Verificar inventario, configuración del gateway, permisos efectivos, pruebas negativas, versionado de metadatos, logs minimizados y vigencia de aprobaciones. Declaración sin evidencia es incompleta, no PASS. El informe de auditoría se genera bajo demanda con criterio, población, cobertura y hallazgos; no necesita una checklist duplicada por documento. `ax-audit-code` examina código y `ax-security-kit` seguridad; reutilizar resultados con alcance válido.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
