# Productos y contratos de datos

Un producto de datos es un activo orientado a un consumidor y propósito con owner, interfaz, calidad y operación. Un contrato de datos explicita el acuerdo sobre esquema, semántica, compatibilidad, disponibilidad, calidad y responsabilidades. ODPS y ODCS son especificaciones de intercambio; los borradores de la skill cubren un subconjunto y no equivalen a validación completa contra el schema oficial.

| Aspecto | Ejemplo `merchant_daily_kpis` |
|---|---|
| Propósito | Indicadores oficiales por comercio y día |
| Granularidad | Una fila por comercio, día y moneda |
| Clave | merchant_id, transaction_date, currency |
| Calidad | Clave no nula/única, aprobadas ≤ intentos |
| SLO | Hora de actualización aprobada por productor y consumidor |
| Acceso | Finalidad analytics y reporting, filtros por comercio |
| Compatibilidad | Cambios de semántica o esquema requieren análisis de impacto |

Registrar contrato si existe interfaz de consumo, producto cuando realmente se ofrece como tal. No exigir un contrato separado para cada tabla interna de tránsito. Pruebas contractuales y reconciliación son evidencia de publicación. Certificación Gold es decisión institucional, no certificación ISO.

## Proceso de acuerdo y cambio

| Paso | Decisión/evidencia |
|---|---|
| Identificación | Confirmar si existe producto o interfaz; el contrato puede aplicarse a una interfaz sin producto comercializado |
| Negociación | Productor y consumidor acuerdan finalidad, semántica, esquema, granularidad, calidad, ventana de disponibilidad, soporte, acceso y cambio |
| Representación | ODCS v3.2.0 describe contrato; ODPS v1.1.0 describe producto y puertos; usar fuentes oficiales autorizadas de la edición acordada |
| Verificación | Validación de esquema, pruebas de contrato, reconciliación y SLO; registrar versión, evidencia y consumidores afectados |
| Publicación | Decisión del owner y consumidores/autoridad según política; registrar versión, fecha, vigencia, referencia y acceso |
| Evolución | Distinguir adición compatible de ruptura semántica o eliminación, notificar, evaluar impacto, migrar y retirar versión previa con autorización |

Ejemplo de cambio: agregar campo opcional puede ser compatible si no cambia significado ni rompe consumidor; cambiar `amount` de moneda original a soles es incompatible aunque el tipo sea el mismo. Mantener puerto/contrato anterior hasta que los consumidores acuerden migración, probar reconciliación y revalidar Gold y AI Semantic.

En la implementación, `data-contract` emite `apiVersion`, `kind`, ID, versión, nombre, `status: draft`, schema y propiedades físicas/lógicas cuando reconocibles. `data-product` emite borrador con puerto de salida vinculado a `contractId`; requiere ID/nombre/propósito/owner/consumidores declarados. El contexto AX y sidecars preservan condiciones no exportadas. No insertar campos inventados para forzar un schema: `validate-standard` contra material autorizado importado; sin esquema oficial local la conformidad no está verificada. El borrador no representa acuerdo ni aprobación.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
