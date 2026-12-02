# Artefactos operativos: generar solo lo aplicable

| Artefacto | Cuándo | Responsable de producción |
|---|---|---|
| Registro de activos | Registrar datos y componentes | Gobierno / catálogo existente |
| Contrato de datos | Interfaz productor-consumidor | Owner y consumidor, borrador ODCS |
| Producto de datos | Producto publicado | Owner, borrador ODPS |
| Modelo semántico | Exposición AI Semantic | Gobierno y plataforma |
| Resultados de calidad | Evaluación de reglas | Motor y responsable |
| AI System Card | Registrar solución IA | AI System Owner |
| AI Release Pack | Revisar un release | Squad y responsables de control |
| Reporte consolidado | Decisión o seguimiento | Bajo demanda |

Riesgos, incidencias, excepciones, aprobaciones y evidencias son registros relacionados, no nuevas fichas por cada actividad. ADR, auditoría de código, revisión de seguridad y planificación se reutilizan de las skills propietarias cuando aportan evidencia. No producir todos los formatos por defecto. Los Markdown del repositorio son conocimiento reutilizable, no templates que el usuario deba completar. Para ejecutar una evaluación local, consultar `implementation.md` y el ejemplo de pagos.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.

## Datos sin IA

Usar el expediente de activo/producto, referencias a catálogo, glosario, CDE, calidad, linaje, retención y decisiones; no emitir AI System Card ni AI Release Pack para un dataset puro. Consultar [ciclo de vida de datos](../04-data-governance/data-lifecycle-profiles.md).
