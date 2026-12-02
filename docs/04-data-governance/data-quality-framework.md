# Calidad de datos: reglas y medición

ISO/IEC 25012 orienta características de calidad; las dimensiones operativas y fórmulas siguientes son AX, no reproducciones del estándar. Evaluar por dato crítico, propósito, capa y contrato. No usar un umbral global fijo.

| Dimensión del pack | Regla ilustrativa de pagos |
|---|---|
| Completitud | transaction_id no nulo |
| Unicidad | clave sin duplicados en su ámbito |
| Validez | currency pertenece a catálogo aprobado |
| Consistencia | importe capturado ≤ autorizado según producto |
| Exactitud | contraste con fuente confiable |
| Integridad | comercio existe en maestro correspondiente |
| Oportunidad | frescura dentro de SLO acordado |
| Reconciliación | liquidación concuerda con transacciones elegibles |

## Métodos y denominadores
Simple: validaciones correctas / validaciones medidas. Cobertura = medidas / elegibles. Ácida: filas que cumplen todas las reglas / filas evaluadas, usando la unión de identificadores de filas con fallo, no la suma de errores. Ponderada: suma de puntuación × peso / suma de pesos, con pesos positivos aprobados y cobertura completa de cada activo.

Ejemplo sintético: 100 filas, 10 reglas, 20 filas con 2 fallas cada una. Calidad simple = 960/1000 = 96%; ácida = 80/100 = 80%. Si una regla no se midió, mostrar cobertura 90% y no publicar ácida como si fuera completa. Si dominios A/B tienen calidad 90%/100%, cobertura completa y pesos 60/40, consolidación 94%. Nunca ocultar una falla crítica por el promedio.

`ax-data-gov` ejecuta un subconjunto de reglas y acepta evidencias externas. El motor canónico calcula a partir de resultados con unidades compatibles; no ejecuta reconciliaciones, exactitud o linaje por sí solo. Las reglas externas deben indicar muestra, elegibilidad, ventana, versión y fallos. Reglas de duplicados deben contabilizar filas afectadas, no solo grupos.

## Catálogo de reglas y métricas por dimensión

| Dimensión | Unidad / fórmula operativa ilustrativa | Validación y límites |
|---|---|---|
| Completitud | valores requeridos presentes / valores requeridos aplicables | nulo definido por tipo; `not_null` nativo |
| Unicidad | filas elegibles no afectadas por duplicidad / filas elegibles | clave y alcance; `unique_non_null` cuenta grupos y filas afectadas; combinar `not_null` cuando obligatorio |
| Validez | filas que cumplen dominio/rango / filas elegibles | `min`, `max`, `allowed_values` aprobadas; no demuestra exactitud |
| Exactitud | valores correctos frente a referencia confiable / valores comparados | evidencia externa; definir tolerancia, población y referencia |
| Consistencia | comprobaciones coherentes / comprobaciones elegibles medidas | comparación entre atributos y sistemas; evidencia externa |
| Integridad referencial | referencias con destino válido / referencias elegibles | evidencia externa; definir nulos permitidos y versión maestro |
| Frescura | ventanas dentro de SLO / ventanas elegibles medidas | definir `event_ts` o carga, zona horaria, retraso, frecuencia y SLO; no confundir timestamp máximo con cobertura |
| Reconciliación | diferencia entre totales comparables (importe/conteo) y proporción si denominador válido | mismo corte, granularidad y moneda; evidencia externa y tolerancia aprobada |

Definir cada regla con ID/versión, activo y campo(s), dimensión, criticidad, origen, predicado, tratamiento de nulos, población/unidad, ventana, umbral, owner, periodicidad y evidencia. Si se usa muestra declarar método y cobertura; no extrapolar. Reglas derivadas de NOT NULL/PK/UNIQUE son candidatos técnicos; las reglas adicionales requieren aprobación y referencia. No inferir reglas de negocio de nombres técnicos. Un SLA es compromiso acordado con consumidor; un SLO es objetivo medible de servicio, por ejemplo latencia de publicación entre cierre y disponibilidad. No fijar valores sin acuerdo.

## Flujo operativo

Definir → aprobar → implementar en pipeline/plataforma → ejecutar sobre versión/corte → almacenar resultado agregado y hash → clasificar violaciones → contener → remediar y revalidar. Ver [remediación](quality-remediation.md). El reporte conserva `eligible`, `evaluated`, fallos, regla y fecha. No publicar valores crudos sensibles. Para calidad simple se necesitan unidades regla-fila homogéneas; la implementación del resumen común exige mismo número de filas por regla. Con resultados de otras unidades, reportar métricas por separado en vez de forzar agregación. Dataset vacío, regla sin medición o denominador cero = pendiente, no 100%. La calidad ácida nativa de CSV usa unión de filas; SQL/BD no obtiene esa unión en el motor actual y debe reportar ácida no determinada si no hay evidencia adecuada. Consolidación ponderada exige cobertura completa y pesos aprobados; no combinar escalas distintas.

Herramientas externas (p. ej. dbt, Soda, Great Expectations, Pandera) pueden ejecutar pruebas y producir evidencia autorizada. No son dependencias instaladas por esta guía ni se invocan automáticamente por la skill. Los umbrales de gobernanza deben venir del pack efectivo o acuerdo aprobado, no de un ejemplo de este documento.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
