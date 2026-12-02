# Perfil Traditional: revisiones formales por etapa

> Guía operativa propia AX, generada desde `framework/profiles/`. No es una metodología oficial de DAMA, DCAM, ISO ni NIST. No modifica el framework ejecutable; los controles, gates y aprobaciones se resuelven desde el pack efectivo.

[Controles canónicos](../03-risk/ai-controls-catalog.md) · [Riesgo y escalamiento](../03-risk/ai-risk-scoring-matrix.md) · [Roles y aprobaciones](../02-governance/ai-decision-rights-raci.md) · [Arquitectura y acceso](../04-data-governance/access-matrix.md) · [Caso integral de pagos](../examples/payments.md) · [Artefactos](artefactos.md) · [Ciclo de vida de datos](../04-data-governance/data-lifecycle-profiles.md).

Organizar la revisión y la responsabilidad por hitos sin crear otro sistema de gestión de riesgos. Adecuado cuando el delivery requiere expedientes por etapa, compras, dependencias externas o auditoría formal. Las vistas documentales se obtienen del mismo registro, no son fuentes de verdad adicionales. Los activos de datos sin IA utilizan su expediente de activo/producto y certificación interna cuando corresponda; la clasificación por tier y AI Release Pack son propios de soluciones IA. Consultar la guía de ciclo de vida de datos.

**Ritmo:** Revisión al completar cada hito y ante cambios materiales. El AI System Owner coordina; las autoridades se determinan por el riesgo efectivo, no por la ceremonia ni por el título de un comité. Un hito de diseño no autoriza producción.

## Intake — Revisión de alcance y clasificación inicial

**Entrada:** Propuesta con finalidad, usuario, dominio, alcance de datos y responsable identificado.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Registra la ficha del caso, beneficio esperado, solución, autonomía, dependencias y criterios verificables de éxito. Declara faltantes sin asignar un tier ficticio. |
| data-owner | Identifica fuentes, finalidad autorizada y sensibilidad. Señala restricciones y datos críticos. |
| risk-owner | Contrasta el contexto de riesgo con la política canónica y registra escalamiento, prohibiciones y cuestiones regulatorias pendientes. |
| data-owner | Identificar y validar dominio, finalidad, owner/steward y consumidores del activo. |

**Evidencia aplicable:**

- AI System Card y referencia al inventario de activos
- Contexto de riesgo, tier calculado/efectivo y justificación de escalamiento
- Riesgos abiertos y responsables
- Registro de datos, dominio, CDE y faltantes aplicables

**Punto de revisión / salida:** Alcance y restricciones registrados; un uso prohibido se bloquea y un contexto incompleto no puede avanzar a release. El trabajo preliminar autorizado no equivale a aprobación.

**Si hay brechas:** Completar información con los responsables; no inventar datos, tier ni aprobación.

**Ejemplo (sintético):** El agente de pagos es A1 y consulta indicadores. Impacto 3 con datos sensibles: T3 base, T2 efectivo. El dueño de pagos delimita comercios y propósito.

## Design — Revisión de arquitectura, datos y diseño de controles

**Entrada:** Ficha y contexto de riesgo; límites del trabajo autorizados.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Define la arquitectura, los componentes y las decisiones de diseño (ADR si existe una decisión relevante); vincula los controles aplicables y su evidencia esperada. |
| data-steward | Revisa semántica, grano, relaciones, reglas de calidad y contratos cuando hay interfaz de consumo; reutiliza el catálogo. |
| data-owner | Revisa autorización por fuente y finalidad; Gold certificado para KPIs oficiales y Silver autorizado para detalle. Registra decisiones fuera del LLM. |
| security-owner | Revisa amenazas, identidades, filtros, permisos, límites, aislamiento, fallos y controles HITL donde correspondan. |
| risk-owner | Define tratamiento, responsables y criterios de revisión de riesgo residual. |
| data-steward | Vincular CDE, glosario, calidad, clasificación, linaje, retención y contrato cuando aplique. |

**Evidencia aplicable:**

- Plan de controles referenciado por ID y hash del pack
- Diseño y decisiones necesarias; contrato semántico si aplica
- Plan de evaluación, datos de prueba, criterios y estrategia de monitoreo/rollback
- Esquema, glosario, reglas DQ, linaje, retención y contrato cuando aplique

**Punto de revisión / salida:** Controles y método de evidencia definidos; los criterios faltantes impiden declarar la validación completa. No iniciar uso no autorizado de datos.

**Si hay brechas:** Devolver los riesgos o diseños sin resolver al responsable; reevaluar aplicabilidad tras cambios.

**Ejemplo (sintético):** Se diseña una vista Gold para tasa oficial y una vista Silver para investigar timeouts. Se prueban joins, permisos de comercio y acceso denegado a Exploratory.

## Validation — Revisión formal de resultados y suficiencia de evidencia

**Entrada:** Versión identificada de solución, fuentes, configuración y protocolo de evaluación; entorno autorizado.

| Rol canónico | Actividad |
|---|---|
| ml-engineer | Ejecuta pruebas de solución, reproducibilidad, regresión y evaluación de modelos/agentes según el tipo; registra entradas, versiones, resultados y límites. |
| data-engineer | Ejecuta reglas de calidad, linaje, frescura y compatibilidad de esquemas; reporta cobertura y fallos críticos. |
| security-owner | Comprueba permisos efectivos, aislamiento, autorización de SQL/herramientas y pruebas de abuso; no adjudica PASS por texto de un prompt. |
| independent-validator | Realiza revisión independiente cuando la política lo exige, sin desarrollar el componente evaluado; verifica protocolo, muestra, umbral aprobado y evidencia. |
| risk-owner | Reevalúa riesgo residual con los resultados y registra acciones abiertas. |
| data-engineer | Ejecutar pruebas de datos y entregar resultados versionados; importar evidencia de controles no automatizados. |

**Evidencia aplicable:**

- Resultados de controles, evaluación, calidad y seguridad; referencias a artefactos
- Versiones/hashes de componentes y evidencia vigente
- Riesgo residual y decisiones pendientes; excepciones autorizadas si aplican
- Resultados de datos y revisión de cobertura y dependencias

**Punto de revisión / salida:** Resultados adjudicados; evidencia faltante es pendiente y un control crítico fallido no queda compensado por promedios. No se declara release elegible si falta una condición canónica.

**Si hay brechas:** Remediar y repetir las pruebas afectadas; registrar nueva evidencia de la versión corregida.

**Ejemplo (sintético):** Se prueba exactitud de SQL, tasa 2/3, acceso del comercio M001 y bloqueo de M002 para usuario no autorizado; se corrige el flujo Exploratory → AI Semantic antes de una nueva evaluación.

## Release — Revisión formal del expediente y decisión institucional

**Entrada:** Expediente de la versión candidata con resultados, riesgos y preparación operativa.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Consolida el AI Release Pack, referencias de despliegue y plan de rollback. Solicita evaluación de elegibilidad y no altera resultados. |
| risk-owner | Revisa tratamiento y escalamiento cuando corresponde; exige decisión autorizada para cualquier riesgo residual aceptado. |
| security-owner | Aporta la decisión/revisión de seguridad exigida por el tier y el alcance de autorización efectiva. |
| release-approver | Decide sobre la versión exacta, luego de verificar las autoridades requeridas por tier, evidencia vigente y condiciones comunes. No confundir decisión registrada con permiso técnico. |
| data-owner | Revisar el expediente de datos y tramitar la decisión institucional de publicación/certificación Gold según política. |

**Evidencia aplicable:**

- AI Release Pack único; estado de gate y faltantes
- Decisiones humanas verificadas, alcance, identidad, vigencia y segregación
- Plan operativo, rollback probado cuando corresponde y referencia al despliegue
- Expediente de activo/producto y referencia a decisión/certificación de datos cuando aplica (AI Release Pack solo para IA)

**Punto de revisión / salida:** Solo una decisión humana autorizada, con las condiciones comunes satisfechas, permite liberar según el proceso institucional. T0 bloquea. Las autoridades de los tiers se consultan en la tabla canónica.

**Si hay brechas:** Mantener versión no liberada; completar evidencia o rediseñar. No usar fast track para omitir revisiones.

**Ejemplo (sintético):** Para el caso T2 se requiere security-owner, risk-owner y release-approver según el pack base; las pruebas sintéticas no son aprobaciones reales.

## Operation — Revisión periódica y revisión extraordinaria por incidente o cambio

**Entrada:** Versión liberada por el proceso institucional y monitoreo activo según riesgo.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Monitorea calidad del servicio, métricas, fallos, costos y cambios; conserva versión y trazabilidad. Coordina suspensión o rollback autorizado ante desviaciones. |
| data-product-owner | Vigila contrato, frescura, calidad y disponibilidad de fuentes; avisa cambios que afecten consumidores. |
| security-owner | Investiga incidentes de permisos, exposición de datos o abuso de herramientas; coordina contención. |
| risk-owner | Revisa riesgo residual y necesidad de nueva clasificación ante cambio de datos, autonomía o impacto. |
| auditor | Revisa expedientes y evidencia con alcance aprobado, sin sustituir ejecución ni autorización. |
| data-steward | Revisar calidad, SLO, incidencias y cambios, con revalidación por impacto. |

**Evidencia aplicable:**

- Métricas operativas y cobertura; incidencias y remediaciones
- Evaluación de impacto y nueva evidencia si hay cambios materiales
- Decisión de continuidad, suspensión o reevaluación cuando corresponda
- Indicadores DQ, incidencias y evidencia de remediación

**Punto de revisión / salida:** Desviaciones e incidentes tienen responsable, plazo y tratamiento; los cambios de alcance vuelven a las etapas afectadas antes de liberar una nueva versión.

**Si hay brechas:** Contener según el plan y escalar; volver a design/validation cuando el alcance cambia.

**Ejemplo (sintético):** Cambio de fórmula de tasa Gold: se identifica el agente afectado, se invalidan pruebas asociadas y se repite evaluación; no se oculta detrás de un promedio.

## Retirement — Revisión formal de retiro y preservación de evidencia

**Entrada:** Decisión propuesta de retiro, reemplazo o término de finalidad; inventario de dependencias.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Identifica consumidores y dependencias, acuerda transición y registra retiro; preserva trazabilidad del expediente. |
| data-owner | Determina conservación de datos/artefactos conforme a la finalidad y obligación aplicable; no elimina por TTL evidencia productiva requerida. |
| data-custodian | Revoca accesos, retira endpoints/jobs/índices y verifica eliminación o retención según política autorizada. |
| risk-owner | Verifica riesgos residuales del retiro y dependencias abiertas. |
| data-custodian | Coordinar revocación, archivo y disposición aprobada y preservar evidencia. |

**Evidencia aplicable:**

- Plan de cierre y dependencias verificadas
- Evidencia de revocación, retención y cierre autorizado
- Registro final de estado
- Evidencia de retiro de datos, revocación, conservación y disposición

**Punto de revisión / salida:** Sin consumidores no tratados; accesos retirados y conservación verificada. El motor registra, no borra datos automáticamente.

**Si hay brechas:** Mantener retiro pendiente hasta que dependencias y retención tengan tratamiento.

**Ejemplo (sintético):** Se deshabilita la identidad del agente de pagos y las vistas que eran exclusivas del agente tras revisar otros consumidores; se preserva el release pack según retención.

## Condiciones comunes de release

- `risk-complete`
- `applicable-controls`
- `approved-thresholds`
- `current-evidence`
- `authorized-human-decision`

Para soluciones IA, las aprobaciones por tier del pack base son (no aplican automáticamente a un dataset puro):

| Tier | Roles de aprobación |
|---|---|
| T0 | Bloqueado |
| T1 | independent-validator, risk-owner, release-approver |
| T2 | security-owner, risk-owner, release-approver |
| T3 | ai-system-owner, release-approver |
| T4 | ai-system-owner, release-approver |

La organización debe verificar la autoridad, identidad, versión, vigencia y segregación. La skill registra y evalúa evidencia; no autoriza el despliegue ni verifica por sí sola el enforcement. Si la política local aprobada difiere, usar el plan y el gate efectivos.

## Fast track

Ruta abreviada de coordinación para casos de menor riesgo; Traditional mantiene revisión explícita del hito. La ruta es una recomendación AX, no una regla normativa ni permiso.

Candidatos: T3, T4.

- Contexto completo y permitido; clasificación efectiva conocida.
- Sin controles aplicables críticos fallidos, sin evidencia pendiente relevante y sin umbrales obligatorios sin aprobar.
- Sin excepción o escalamiento pendiente; cambios materiales vuelven a evaluarse.
- Se mantienen las condiciones y autoridades canónicas de release y la revisión de la versión.

Usar la revisión ordinaria o bloquear según la política. Para T1/T2 no aplicar ruta abreviada de bajo riesgo; T0 bloquea.

## Vistas sin duplicación

Presentar un resumen por hito a partir del AI Release Pack y del catálogo enlazado; generar Word/PDF/Excel solo si un destinatario lo requiere. No solicitar copia manual de las fichas en cada comité.

## Retorno y cambios

Registrar revisión y versión. Un hallazgo reabre solo las etapas y controles afectados, no crea otro expediente independiente. Aprobaciones de versiones distintas no se reutilizan sin reevaluación.

## Ejemplo de revisión abreviada

Un asistente informativo A0, impacto 1, sin datos sensibles, decisiones críticas, acciones irreversibles ni uso prohibido se clasifica T4 con el pack base. Puede agrupar revisiones de intake/diseño; la aprobación de release por los roles canónicos y los controles aplicables siguen siendo necesarios.
