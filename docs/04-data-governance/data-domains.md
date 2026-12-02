# Dominios, glosario y datos críticos

## Organización
Los dominios permiten gobernar significado y responsabilidad, sin confundir dominio de datos con bounded context o Service Domain BIAN. Un mapa AX puede distinguir macrodominio, dominio, subdominio, objeto y elemento cuando aporta claridad; no se exige una profundidad fija. Un producto de datos puede combinar varios objetos y dominios.

| Nivel ilustrativo | Ejemplo |
|---|---|
| Macrodominio | Pagos |
| Dominio | Transacciones |
| Subdominio | Autorizaciones |
| Objeto | Autorización de pago |
| Dato crítico (CDE) | Monto autorizado, moneda, estado |

## Glosario y catálogo
Glosario: significado, sinónimos, definición aprobada, owner. Diccionario: tipo, formato, nulabilidad, restricciones técnicas. Catálogo: referencias de activos, clasificación, fuentes, relaciones y metadatos. El registro vincula los tres conceptos por identificador; no se crea una copia por cada consumidor. El owner define qué datos son críticos por impacto, obligaciones, decisiones y dependencias. El steward mantiene reglas, definiciones y tratamiento de incidencias. `ax-domain-kit` aporta referencias BIAN/DDD, no equivalencias automáticas.

Ejemplo: `authorization_rate` tiene definición de numerador/denominador, filtros y población aprobados. Su valor se consulta desde Gold para reportes oficiales; el detalle subyacente de Silver se expone de forma autorizada para diagnóstico.

## Implementar dominio y CDE

1. Identificar procesos, decisiones, sistemas fuente, consumidores y entidades. Separar fronteras semánticas de las aplicaciones: una aplicación puede servir varios dominios.
2. Asignar owner con autoridad sobre finalidad y significado, steward para mantenimiento. Definir glosario: ID, término, definición, unidad, alcance, sinónimos, owner, fecha/vigencia, estado de revisión y fuente. Vincular cada elemento a columnas y reglas DQ, sin inferir por nombre.
3. Priorizar CDE por impacto de error, dependencia de decisiones, riesgo contractual/regulatorio y criticidad operativa. No todos los campos sensibles son CDE ni todos los CDE son personales. Registrar justificación y aprobar la lista; revisar ante cambio de proceso.
4. Ejemplo: `amount` = monto de autorización en moneda original, decimal, no monto liquidado; `currency` = moneda de transacción según catálogo autorizado; `authorization_rate` = aprobadas/intentos elegibles, excluir reversos solo según definición aprobada. Si dos áreas necesitan métricas distintas, crear términos contextualizados, no sobrescribir una definición oficial.

La skill conserva `domain`, `subdomain`, `data_object`, `critical_data_elements` (columnas existentes) y `business_terms` declarados. El glosario y las decisiones se administran en catálogo institucional; no existe un motor de aprobación de términos separado.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
