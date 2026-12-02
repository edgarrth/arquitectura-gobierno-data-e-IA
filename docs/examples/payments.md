# Ejemplo integral: gobierno de pagos y agente SQL

Caso sintético para practicar, no evidencia real ni aprobación. El objetivo es consultar operaciones y tasas oficiales sin exponer información de otros comercios. Reutiliza un solo registro de activos, una ficha de solución y un AI Release Pack. El perfil Agile no altera controles.

## Datos y publicación

| transaction_id | merchant_id | currency | amount | status | decline_reason |
|---|---|---|---:|---|---|
| T001 | M001 | PEN | 150 | APPROVED | — |
| T002 | M001 | PEN | 200 | DECLINED | TIMEOUT |
| T003 | M002 | PEN | 350 | APPROVED | — |

Bronze conserva la ingesta original; Silver valida identificadores, moneda, estado y calidad. Registros inválidos se aíslan a Quarantine. Las tres filas de arriba son Silver sintético válido. Gold agrega por fecha, comercio y moneda, conservando denominadores:

| Comercio | Moneda | Intentos | Aprobadas | Tasa |
|---|---|---:|---:|---:|
| M001 | PEN | 2 | 1 | 50% |
| M002 | PEN | 1 | 1 | 100% |

La tasa global es 2/3 = 66.67%, no el promedio de 50% y 100%. Una consulta oficial usa Gold certificado; investigación de timeouts usa Silver autorizado. AI Semantic define vistas, columnas, grano, cardinalidad, filtros, métrica, sinónimos y finalidad; el agente consulta solo la superficie autorizada. No enviar datos de tarjeta reales al LLM. Exploratory toma una muestra autorizada y temporal para experimentar; nunca se consume como fuente productiva.

## Riesgo y evaluación

Contexto ilustrativo: impacto 3, autonomía A1, datos sensibles sí, sin decisión financiera crítica, acción irreversible ni uso prohibido. Tier base T3, efectivo T2 por datos sensibles. El caso de ejemplo incluye un flujo no permitido Exploratory → AI Semantic para detectar la infracción. La clasificación no constituye aprobación de riesgo ni release.

| Prueba | Resultado esperado |
|---|---|
| Tasa oficial global | 66.67% para el conjunto completo autorizado |
| Rechazos por timeout | T002, cuando el usuario tiene acceso al comercio M001 |
| M001 consulta datos de M002 | Denegado por la política efectiva |
| Consulta a Bronze o Exploratory | Denegado |
| Join no aprobado | Denegado o solicitud de nueva definición |
| Autorización semántica vencida | Bloqueo |
| Alteración de fórmula Gold | Revisar impacto y repetir validación |

Se conserva la versión de metadatos, consultas de referencia, identidad y resultado, sin publicar valores sensibles en logs. La organización aprueba umbrales y adjudica evidencia antes del release. Medir Result Accuracy, autorización SQL y Task Completion si aplican; los juicios externos requieren protocolo.

## Ejecución local

El repositorio incluye `examples/payments/case.json` como insumo ejecutable del motor canónico. Desde la raíz ejecutar `python scripts/governance.py --help` y usar la operación `plan` con el caso. En una skill instalada, `python scripts/ax_cli.py framework plan --input caso.json` desde el workspace del usuario genera requisitos candidatos. `ax-data-gov` verifica publicaciones y TTL declarados, gestiona evidencia y genera AI Release Pack. No confundir ese plan con un permiso real de acceso.
