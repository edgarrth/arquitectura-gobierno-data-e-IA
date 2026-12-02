# Registro de activos y metadatos

El catálogo es el punto de descubrimiento y gobierno, no un nuevo Excel obligatorio. Reutilizar OpenMetadata, Glue u otro catálogo autorizado; importar referencias cuando estén disponibles. Diferenciar datos técnicos, de negocio, operacionales y de gobierno.

| Campo | Uso |
|---|---|
| ID estable, nombre, tipo, capa y dominio | Identificar activo y aplicabilidad |
| Owner, steward y criticidad | Responsabilidad y prioridad |
| Esquema, campos, términos y granularidad | Interpretación técnica/funcional |
| Clasificación y columnas autorizadas | Mínimo privilegio |
| Finalidad, consumidores y contrato | Condiciones de consumo |
| Fuente y linaje | Trazabilidad de transformaciones |
| Calidad, frescura y retención | Aptitud de uso y ciclo de vida |
| Versión, hash, autorización y evidencias | Reproducibilidad y aprobación |

El registro de dataset no implica certificación. Para Gold, conservar referencia de certificación interna y autorización vigente. Para AI Semantic agregar su contrato semántico; para Exploratory finalidad, TTL, fuente y política de borrado. Los campos desconocidos se registran como pendientes; no inventar metadatos. Ver el ejemplo integral de pagos.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
