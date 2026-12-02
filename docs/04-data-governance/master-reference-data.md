# Gobierno de datos maestros y de referencia (MDM/RDM)

> DAMA-DMBOK aporta la distinción temática; las actividades y modelos siguientes son guía AX. No se incorpora un motor MDM/RDM al pack: reutilizar capacidades institucionales.

**Master Data Management (MDM)** gestiona identidades y atributos compartidos de entidades de negocio (comercio, cliente, producto). **Reference Data Management (RDM)** gestiona valores permitidos y correspondencias (monedas, estados, códigos de país, rubros). Una tabla de hechos transaccionales no es un maestro. Un registro maestro autorizado tampoco equivale a un dato Gold certificado para cualquier uso.

| Actividad | MDM | RDM |
|---|---|---|
| Ownership | Owner de entidad y steward por atributos | Owner del dominio de códigos y steward |
| Identificación | ID persistente, claves de origen, correspondencias | Código, significado, versión, fuente y vigencia |
| Cambios | Reglas de match/merge y supervivencia aprobadas; reversible cuando aplique | Altas, bajas, reemplazos, vigencia desde/hasta |
| Calidad | Unicidad, completitud, integridad, duplicados y falsos matches | Unicidad por ámbito y vigencia, validez, cobertura de mapeo |
| Distribución | API/eventos/datasets autorizados, contratos y linaje | Publicación versionada, mapeos, suscriptores y compatibilidad |
| Incidencia | Resolver conflictos con steward; conservar trazabilidad | Aislar códigos desconocidos; no mapear silenciosamente a otro significado |

## Ejemplo aplicado a pagos

El sistema adquirente usa comercio `M-123` y CRM `C-879` para la misma entidad. La plataforma MDM registra correspondencia verificada con `merchant_id` corporativo. El steward adjudica coincidencias ambiguas; no unir por nombre solamente. Fuente de cada atributo y regla de precedencia quedan trazadas. El catálogo de estados distingue `AUTHORIZED`, `CAPTURED` y `REVERSED` y mapea códigos de origen según su versión efectiva. Una moneda o estado desconocido se registra como excepción de calidad; no se inventa categoría por defecto.

## Evidencia y automatización

En catálogo vincular entidades maestras, consumidores, responsables, reglas de matching/mapping, evidencia de calidad, cambios y contratos. `ax-data-gov` registra activos, evalúa reglas de unicidad/valores aprobados, importa linaje y evidencia externa; no ejecuta deduplicación, matching probabilístico, survivorship, sincronización maestra ni cambios de catálogo. Probar esas operaciones en plataforma y registrar evidencia para controles aplicables (ownership, calidad, catálogo, linaje y contratos).
