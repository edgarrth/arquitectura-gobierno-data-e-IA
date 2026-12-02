# Retención, archivo, disposición y ciclo de vida de datos

> Guía AX para DAT-012 y controles relacionados. No prescribe periodos legales universales. La autoridad competente debe verificar legislación, contratos, finalidad y política corporativa.

| Decisión | Cómo definirla y verificarla |
|---|---|
| Alcance | Inventario por activo, clasificación, finalidad, origen y copias; incluir cachés, backups, extractos, features, embeddings y logs cuando correspondan |
| Plazo | Fecha/evento disparador (p. ej. cierre de relación), periodo y unidad, fuente aprobada, responsable y revisión; distinguir retención mínima de eliminación máxima |
| Bloqueo | Legal hold u obligación de preservación prevalece cuando aplica; registrar referencia, alcance, responsable y liberación |
| Archivo | Ubicación, cifrado, acceso restringido, integridad y recuperación probada; evitar consumo fuera de finalidad |
| Disposición | Eliminación o anonimización evaluada, método aprobado, dependencias, evidencia de ejecución y manejo de backups |
| Verificación | Registrar versión, fecha, sistema, alcance, resultado y pendientes; no afirmar eliminación por vencimiento de TTL |

## Cambios y retiro

El ciclo de vida cubre registrar, diseñar, validar, publicar, operar y retirar. Antes de retirar, inventariar dependencias transitivas y consumidores; avisar, migrar contratos o aplicar alternativa aprobada; revocar accesos, despublicar y actualizar catálogo. Eliminar solo por procedimiento institucional autorizado; preservar evidencia según obligación. La retención de evidencia puede ser distinta de la del activo. No borrar evidencia al eliminar el entorno temporal.

Ejemplo sintético: dataset exploratorio de comercios se crea con finalidad PoC y TTL del pack vigente. Al vencer se bloquea su uso y se solicita disposición en plataforma; el motor indica vencimiento, no prueba borrado. Los artefactos de un modelo promovido se registran en repositorio gobernado con política propia. Para históricos de liquidación, el owner consulta la política aprobada y el área competente, no extrapola el TTL Exploratory. Una réplica o backup no desaparece por eliminar una vista.

`ax-data-gov` conserva contexto de retención, referencias y evidencia; `exploratory-check` evalúa vigencia declarada, `dependency-impact` analiza dependientes registrados. No ejecuta borrados, legal hold, retención cloud ni retiros automáticos. Ver [Exploratory](../12-reference-architecture/exploratory.md) y [linaje](data-lineage-standard.md).
