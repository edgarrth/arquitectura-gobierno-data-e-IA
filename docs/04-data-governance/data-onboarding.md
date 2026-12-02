# Onboarding y registro de activos de datos

> Proceso operativo AX. Aplicable a tablas, archivos, eventos, vistas, datasets y productos, independientemente de su consumo por IA. El motor actual registra datasets tabulares normalizados; otros tipos se gobiernan mediante catálogo institucional y evidencia.

## Entradas y secuencia

| Paso | Entrada / actividad | Resultado / revisión |
|---|---|---|
| Descubrimiento | Fuente, responsable técnico, finalidad, usuarios y alcance autorizado; buscar duplicado en catálogo | Identificador estable; si existe, actualizar su versión |
| Identidad | Esquema, tipo, capa, dominio, granularidad, claves; distinguir declarado de observado | Inventario inicial, faltantes visibles |
| Responsabilidad | Owner, steward, productor, consumidores y custodio; validar mandato | Asignación documentada, sin inventar identidades |
| Clasificación | Identificar datos personales/financieros, sensibilidad por campo, CDE, obligaciones y ubicación | Clasificación candidata y autorización humana |
| Diseño | Mapear flujo, contratos/producto cuando aplican, reglas DQ y retención, política de acceso, SLO | Controles por activo, criterios verificables |
| Implementación | Ingesta y transformaciones, linaje, pruebas de calidad y seguridad; evidencia versionada | Resultados con hash, estado y pendientes |
| Publicación | Revisar elegibilidad, autorización y certificación Gold cuando corresponda | Decisión institucional; registrar acceso y consumidores |

Si faltan owner, finalidad, origen, clasificación, contrato aplicable o evidencia exigida, registrar el faltante; no afirmar cumplimiento ni habilitar uso no autorizado. El registro no es permiso de lectura. La exploración preliminar requiere su propia autorización. DDL no demuestra linaje, integridad efectiva ni acceso.

## Ejemplo sintético

`payment_txn` llega desde switch; `transaction_id`, `merchant_id`, `amount`, `currency`, `event_ts`. Dominio Pagos/Transacciones; capa Silver; dueño funcional y steward designados en el ejemplo. Finalidad: conciliación. DDL sugiere NOT NULL y PK, pero el dominio de monedas y los umbrales se acuerdan con el owner. El productor declara frecuencia y latencia; el consumidor acuerda SLO. `merchant_id` se vincula al maestro y se comprueba integridad por evidencia externa. Los rechazos no van a consumo. Si no existe fuente confiable para verificar monto, exactitud queda pendiente. Para publicar Gold, aplicar [certificación](data-certification.md).

## Ejecución y registros

`ax-data-gov` puede transformar DDL simple/JSON normalizado en registro candidato, reglas, borrador de contrato, producto solo si se declara, y candidatos de clasificación. `db discover` requiere alcance y permiso; profiling/quality requiere permiso adicional sobre lecturas agregadas. El registro institucional puede ser OpenMetadata, Glue u otro autorizado; el expediente local guarda referencias, no copia indiscriminadamente datos ni sincroniza un catálogo remoto. Ver [catálogo](dataset-registry.md), [contratos](data-products-contracts.md), [mapa operativo](data-gov-skill-operations.md).
