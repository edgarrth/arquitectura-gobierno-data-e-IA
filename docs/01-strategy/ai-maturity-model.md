# Madurez y plan de mejora

DCAM sirve de referencia para evaluar capacidades de gestión de datos; ISO/IEC 42001 y NIST AI RMF orientan el sistema de gestión y los procesos de riesgo IA. Para evaluación utilizar `ax-assessment`, con instrumentos autorizados o rúbricas AX identificadas como derivadas. No utilizar una escala propia como certificación DCAM, DAMA, ISO o NIST.

## Qué observar
| Capacidad | Evidencia útil | Brecha ilustrativa |
|---|---|---|
| Estrategia | Objetivos y cartera con responsables | No hay sponsor |
| Gobierno | Política, roles y decisiones | Owners incompletos |
| Datos | Glosario, linaje, contratos y calidad | Origen de features desconocido |
| Riesgos | Clasificaciones y tratamientos | Evaluaciones sin evidencias |
| Modelos y GenAI | Validación, registros, gates | Prompts sin versión |
| Operación | Monitoreo, incidentes y rollback | Drift sin responsable |
| Auditoría | Evidencias verificables y seguimiento | Excepciones vencidas |

El resultado de madurez es diagnóstico organizacional, no sustituye la evaluación de cada release. Priorizar brechas de controles críticos primero, después capacidades transversales. Reutilizar las evidencias de gobierno y documentar cobertura e incertidumbre. Para la ejecución del plan usar `ax-tech-strategy` y `ax-project-kit`.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
