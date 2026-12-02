# Incidencias de calidad y remediación

Una incidencia referencia activo, regla, resultado, severidad, población afectada, impacto y responsable. No confundir una infracción con una incidencia independiente por cada fila.

| Etapa | Resultado |
|---|---|
| Detectar | Resultado con regla y evidencia |
| Clasificar | Criticidad, alcance, afectados y dependencias |
| Contener | Aislamiento, suspensión de consumo o fallback autorizado |
| Investigar | Causa raíz y cambios recientes |
| Remediar | Acción, owner y plazo aprobado |
| Verificar | Reejecutar regla con cobertura y comparar |
| Cerrar | Decisión del responsable y evidencia |

Ejemplo: importación de pagos contiene estados fuera del catálogo. Se separan a Quarantine, se registra causa y no se publican en Gold ni AI Semantic. El equipo corrige el mapeo y reprocesa hacia Silver con nueva validación. Si el KPI se vio afectado, se registra el periodo y se rectifica el resultado. No editar resultados originales para aparentar cumplimiento.

## Gestión y cierre verificable

Registrar identificador de incidencia, regla/versión, activo/corte, población y severidad, owner, fecha, consumidores afectados, evidencia, causa raíz, contención, plazo acordado, acción y verificación. Estados conceptuales (no enums nuevos del motor): abierta → contenida → en remediación → verificada → cerrada; reabrir si reincide. Para causa raíz revisar ingestión, transformación, catálogo de referencia, cambios de contrato y origen; no modificar el valor sin trazabilidad. Si falló una regla crítica, aplicar contención y escalamiento conforme a política; no usar promedio para permitir consumo.

Ejemplo: 12 filas de 1000 con estado desconocido, 2 consumidores afectados. Aislar filas según política; investigar versión del mapeo; corregir transformación; reprocesar corte; ejecutar misma regla y reconciliación; registrar resultado, actualizar impacto de Gold y notificar consumidores. El dueño verifica evidencia antes del cierre. Si no se ejecutó prueba, no cerrar como resuelto. La skill calcula reglas soportadas y conserva evidencia; el sistema de tickets y el workflow de remediación son institucionales.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
