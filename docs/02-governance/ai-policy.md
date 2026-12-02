# Política integrada de datos e IA

## Principios
Finalidad legítima, valor, minimización, seguridad, calidad, trazabilidad, responsabilidad, proporcionalidad y supervisión humana. Mantener inventario de sistemas y datos incluidos proveedores. Evitar usos prohibidos y tratar impactos en clientes, trabajadores, terceros y grupos afectados. Los derechos y bases legales se verifican para la jurisdicción y contexto.

## Aplicación
La fuente ejecutable son las políticas del JSON, no esta explicación. La organización aprueba la versión y define apetito de riesgo, umbrales y delegaciones. Los entornos de PoC no son excepciones de seguridad. Los agentes productivos utilizan AI Semantic para acceder a datos empresariales; los datos exploratorios no alimentan producción.

| Evento | Decisión |
|---|---|
| Uso o finalidad no autorizados | Bloquear y revisar |
| Cambio de fuente, herramienta, prompt, modelo o permisos | Reevaluar impacto y evidencia |
| Incumplimiento de control | Registrar hallazgo y tratamiento |
| Control crítico no exceptuable | No liberar por simple aceptación de riesgo |
| Incidente de impacto | Contener, escalar y revisar |

Ver [políticas y fuentes](../03-risk/mapeo-estandares.md), [riesgos](../03-risk/ai-risk-framework.md) y [excepciones](../09-audit-compliance/evidence-requirements.md).

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
