# Ciclo de vida de datos: Traditional y Agile

> Especialización operativa AX de los perfiles comunes, no un tercer perfil. El pack efectivo determina controles, flujos y decisiones. Los tiers de riesgo IA y AI Release Pack aplican cuando hay un sistema IA; no asignarlos a un dataset puro. Para datos, expediente de activo/producto, evidencias y decisión institucional de publicación. Los pasos no añaden gates ni roles ejecutables.

| Etapa común | Traditional (hitos) | Agile (flujo incremental) | Evidencia de datos común |
|---|---|---|---|
| intake | Revisar alcance, dominio, fuente, owner, finalidad y criticidad antes de diseño | Discovery, backlog de CDE y dependencias; criterios de Ready | Registro de activo, dueño y clasificación inicial, faltantes |
| design | Revisar arquitectura, modelo, contrato/consumo, DQ, retención y acceso | Refinement de producto; criterios verificables por incremento; contrato versionado | Plan de controles, esquema, términos, política, reglas/SLO, linaje de diseño |
| validation | Revisión formal de datos, pruebas, seguridad y reconciliación | CI/CD ejecuta pruebas del incremento; adjuntar resultados y revisión de excepciones | Resultados y cobertura, linaje observado, evidencia adjudicada |
| release | Revisión de expediente y autorización institucional; certificación Gold si aplica | Gate de release independiente de merge; mismo requisito de decisión/certificación | Elegibilidad, referencias de autorización, versión, consumidores y vigencia |
| operation | Revisar periódicamente calidad, acceso, cambios, costos e incidentes | Observabilidad por evento, backlog continuo; contener críticos de inmediato | Métricas, SLO, incidencias, evidencias de remediación, dependencias |
| retirement | Hito formal de retiro, migración y disposición | Cierre de capacidad/producto; migrar consumidores y revocar | Plan/registro de retiro, archivo, revocación y disposición comprobada |

## Caso exclusivamente de datos

Para `merchant_daily_kpis`, Traditional revisa el diseño de granularidad, contrato y DQ antes de construcción, valida el corte de reconciliación y revisa el expediente antes de publicar. Agile entrega primero métricas básicas por incremento con pruebas versionadas y luego conciliación, pero no publica como Gold certificado hasta obtener la misma evidencia y decisión institucional. Ambos mantienen el mismo catálogo, controles, finalidad, umbrales y reglas de acceso. El cambio de perfil solo cambia la coordinación.

## Caso integrado de datos e IA

Si un agente SQL usa el producto, conservar la evidencia de calidad de la versión de datos y autorización AI Semantic, y vincularla al AI Release Pack de la solución. El riesgo de la IA se clasifica por el método canónico; el dato mantiene sus controles propios. Un cambio de definición del KPI exige revisar dependientes en ambos expedientes. Fast track T3/T4 es una vía de coordinación de IA, no una dispensa de certificación de datos. Consultar [Traditional](../13-perfiles/traditional.md), [Agile](../13-perfiles/agile.md) y [comparación](../13-perfiles/comparison.md).
