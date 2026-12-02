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

## Metadatos y administración del catálogo

| Tipo | Ejemplos | Fuente confiable / revisión |
|---|---|---|
| Técnico | schema, claves, tipo, columna, fuente, partición | discovery/DDL, steward y custodio verifican |
| Negocio | definición, unidad, granularidad, KPI, término, dominio | owner y consumidor, glosario aprobado |
| Operacional | versión de job, ejecución, volumen, última carga, SLO | observabilidad y linaje de ejecución |
| Gobierno | owner, steward, CDE, sensibilidad, permiso, retención, certificación | autoridad y expediente, vigencia y hash |

Asignar ID persistente; vincular inventario técnico con glosario, producto y contrato, no repetir su contenido. Antes de registrar, buscar por sistema/namespace/tabla e identidad funcional; distinguir alias de activo nuevo. Ante cambio de schema o significado, evaluar consumidores y versionar. Mantener fecha de actualización, evidencia y campos pendientes. Retirar de descubrimiento cuando deje de ser consumible, preservando historial autorizado. Medir cobertura de activos descubiertos y campos registrados, no solo conteo de registros.

`catalog` expone inventario local. El conector `db discover` importa metadatos autorizados, no actualiza automáticamente un catálogo empresarial. No incluir secretos, datos de filas ni valores de ejemplos reales sensibles. Para reportes, usar referencias y resúmenes sanitizados.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
