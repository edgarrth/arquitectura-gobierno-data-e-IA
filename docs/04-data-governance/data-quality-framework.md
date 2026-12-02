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

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
