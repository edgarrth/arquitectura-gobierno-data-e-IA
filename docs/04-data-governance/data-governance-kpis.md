# Indicadores operativos de gobierno de datos

> Métricas AX, no métricas obligatorias de DAMA, DCAM o ISO. Definir universo, ventana, fuentes, owner y umbral institucional antes de usar un indicador como gate. Los indicadores de gobierno no sustituyen los controles por activo.

| Indicador | Fórmula y universo | Fuente / responsable de seguimiento |
|---|---|---|
| Cobertura de ownership | activos en alcance con owner verificado / activos inventariados en alcance | catálogo / gobierno y owners |
| Cobertura de catalogación | activos con registro vigente / activos descubiertos en alcance | catálogo y discovery / steward |
| Cobertura de CDE | CDE con definición, owner y regla aprobada / CDE identificados | glosario/reglas / steward |
| Cobertura de clasificación | campos con clasificación validada / campos sujetos a clasificación | catálogo / owner y seguridad |
| Calidad simple, ácida, ponderada | ver [definiciones de calidad](data-quality-framework.md); mostrar cobertura y críticos | resultados por regla / ingeniería y steward |
| Cumplimiento de frescura | ventanas entregadas dentro de SLO / ventanas elegibles medidas; reportar cobertura | observabilidad / plataforma |
| Cobertura de linaje | activos requeridos con linaje revisado / activos a los que se exige | catálogo/eventos / custodia |
| Cobertura de contratos | interfaces aplicables con contrato vigente / interfaces identificadas que lo requieren | registro de contratos / productor-consumidor |
| Gold certificado | activos Gold con certificación vigente / activos Gold registrados | catálogo/expediente / gobierno |
| Remediación a tiempo | incidencias con vencimiento en ventana cerradas verificadamente antes de plazo / incidencias con vencimiento en ventana | sistema de incidencias / steward |
| Exposición y excepciones | conteo de accesos sin evidencia, excepciones vencidas y activos Exploratory vencidos; separar universos | seguridad, expediente / responsables de control |
| Costos atribuibles | costo con dominio/producto identificado / costo medido en alcance | FinOps / data product owner |

## Cómo operar el indicador

- Usar IDs estables y corte temporal; no confundir ausencia de registro con ausencia de activo. Mostrar población desconocida; denominador cero = no determinado. Separar métricas por dominio, capa y criticidad; mostrar numerador y denominador.
- Registrar baseline y objetivo aprobados. Una caída de cobertura no puede ocultarse reduciendo el denominador sin explicar el cambio. Escalar fallas críticas por evento, no esperar el informe mensual.
- Ejemplo sintético: 40 activos registrados, 36 con owner validado = 90%; 8 Gold de los cuales 6 tienen certificación vigente = 75%; 2 no deben interpretarse como Gold certificado si el registro no demuestra decisión. Si hay 5 activos por descubrir, no extrapolar el 90% a toda la organización.
- Vincular dashboard con evidencia y backlog de remediación. `catalog`, `quality`, `quality-weighted`, `compliance` y `report` aportan cortes locales; consolidación empresarial, frescura operativa y SLA de incidencias requieren fuentes externas. Ver [dashboard](../10-kpis/governance-dashboard.md).
