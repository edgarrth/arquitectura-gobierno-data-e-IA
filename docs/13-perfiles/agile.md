# Perfil Agile: gobierno integrado al delivery

> Guía operativa propia AX, generada desde `framework/profiles/`. No es una metodología oficial de DAMA, DCAM, ISO ni NIST. No modifica el framework ejecutable; los controles, gates y aprobaciones se resuelven desde el pack efectivo.

[Controles canónicos](../03-risk/ai-controls-catalog.md) · [Riesgo y escalamiento](../03-risk/ai-risk-scoring-matrix.md) · [Roles y aprobaciones](../02-governance/ai-decision-rights-raci.md) · [Arquitectura y acceso](../04-data-governance/access-matrix.md) · [Caso integral de pagos](../examples/payments.md) · [Artefactos](artefactos.md) · [Ciclo de vida de datos](../04-data-governance/data-lifecycle-profiles.md).

Integrar gobierno en el flujo de producto con la mínima documentación útil y evidencia acumulativa. Adecuado para squads y releases frecuentes. La ficha y el AI Release Pack se actualizan sobre la misma identidad de solución y versión; el backlog referencia controles, no crea políticas nuevas. Los activos de datos sin IA utilizan su expediente de activo/producto y certificación interna cuando corresponda; la clasificación por tier y AI Release Pack son propios de soluciones IA. Consultar la guía de ciclo de vida de datos.

**Ritmo:** Discovery y refinement completan alcance y requisitos; cada cambio entrega evidencia con CI/CD cuando es automatizable. Revisiones especializadas ocurren cuando se detecta riesgo o faltantes; la decisión de release sigue siendo humana y proporcional al tier. No imponer una ceremonia, comité o documento por sprint.

## Intake — Discovery: registrar y clasificar

**Entrada:** Hipótesis de caso, finalidad y dueño candidato; acceso preliminar a datos solo si autorizado.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Registra el caso en la ficha y acuerda objetivo, criterios de aceptación y responsable; incorpora faltantes al backlog. |
| data-owner | Identifica fuentes y restricciones, propósito permitido y sensibilidad antes de iniciar exploración. |
| risk-owner | Determina contexto y tier efectivo cuando exista evidencia; bloquea usos prohibidos y escala dudas. |
| data-owner | Identificar y validar dominio, finalidad, owner/steward y consumidores del activo. |

**Evidencia aplicable:**

- Ficha única con contexto y referencias a activos
- Tier y justificación o pendiente; backlog de decisiones
- Registro de datos, dominio, CDE y faltantes aplicables

**Punto de revisión / salida:** Definition of Ready de discovery: alcance, dueño y límites identificados; la incertidumbre tiene responsable y no implica habilitar producción.

**Si hay brechas:** Resolver dudas mediante discovery autorizado; detener uso prohibido o datos no autorizados.

**Ejemplo (sintético):** El squad registra el agente SQL de pagos (A1, impacto 3, datos sensibles): T3 base, T2 efectivo. Abre tareas para validar vistas y autorización.

## Design — Refinement: controles como criterios de aceptación

**Entrada:** Caso registrado; plan de controles candidato obtenido con la versión efectiva del pack.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Convierte los controles aplicables en criterios de aceptación ligados a historias; decide qué evidencia es automatizable y qué exige revisión humana. |
| data-steward | Define semántica, grano, claves, relaciones, métricas y calidad mediante catálogo, sin duplicar metadatos. |
| data-owner | Valida intención de uso y autorización de Silver/Gold y documentos; requiere Gold para la definición oficial si existe. |
| security-owner | Acompaña threat modeling y define pruebas de permisos, límites y HITL cuando corresponde. |
| risk-owner | Alinea tratamiento del riesgo y escalamiento con el backlog y acuerdos de aceptación. |
| data-steward | Vincular CDE, glosario, calidad, clasificación, linaje, retención y contrato cuando aplique. |

**Evidencia aplicable:**

- Plan de controles por ID y referencias en backlog
- Contratos y modelo semántico cuando aplican
- Protocolo de evaluación, pruebas y monitoreo por versión
- Esquema, glosario, reglas DQ, linaje, retención y contrato cuando aplique

**Punto de revisión / salida:** Definition of Ready de implementación: alcance e inputs autorizados, controles y criterios de aceptación identificados. Umbrales pendientes se resuelven antes de gate; no inventar valores.

**Si hay brechas:** Refinar historia, dividir trabajo o escalar; no ocultar riesgo con una tarea cerrada.

**Ejemplo (sintético):** Historias incluyen vista Silver para timeouts, Gold para KPIs, bloqueo de joins no aprobados y denegación de otros comercios.

## Validation — Build, CI/CD y revisión bajo demanda

**Entrada:** Cambios versionados, criterios vinculados y datos/entorno de prueba autorizados.

| Rol canónico | Actividad |
|---|---|
| ml-engineer | Integra pruebas determinísticas y evaluaciones específicas en el pipeline; registra versión, métrica, conjunto de casos, salida y limitaciones. |
| data-engineer | Ejecuta calidad, contrato, linaje y regresión semántica; reporta fallas por activo y cobertura. |
| security-owner | Revisa evidencias de autorización efectiva, ataques, límites y segregación; solicita pruebas adicionales si falta cobertura. |
| independent-validator | Realiza revisión independiente cuando la política canónica la exige; usa evidencia acumulada, no reemplaza la validación con una demo. |
| risk-owner | Reevalúa el riesgo residual conforme se completan los controles; registra pendientes. |
| data-engineer | Ejecutar pruebas de datos y entregar resultados versionados; importar evidencia de controles no automatizados. |

**Evidencia aplicable:**

- Resultados de pipeline vinculados a commit, datos y versión de solución
- Evidencia de controles y revisión de resultados externos
- Riesgos, incidencias y remediación actualizados en el expediente
- Resultados de datos y revisión de cobertura y dependencias

**Punto de revisión / salida:** Definition of Done del incremento: evidencia de controles aplicables disponible o brecha visible con responsable; incremento no equivale a autorización productiva. No promover con críticos fallidos.

**Si hay brechas:** Corregir historia y repetir controles impactados; conservar evidencia anterior con su alcance.

**Ejemplo (sintético):** El pipeline compara SQL esperado y tasa 66.67%, prueba límites de comercio, frescura, joins y denegación de Exploratory; el flujo inválido detectado genera tarea de remediación.

## Release — Release gate: AI Release Pack acumulado

**Entrada:** Release candidato versionado, expediente con controles, riesgos, métricas y evidencia actualizada.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Ejecuta evaluación de elegibilidad del expediente, enlaza resultados y condiciones pendientes; solicita las aprobaciones humanas requeridas. |
| risk-owner | Revisa y escala riesgo residual cuando el tier lo requiere. |
| security-owner | Confirma revisión exigida y hallazgos de autorización del alcance; no concede permisos por completar una tarea. |
| release-approver | Toma decisión humana por versión y alcance conforme a autoridades canónicas. El CI/CD solo aplica la decisión verificable; no genera aprobación por sí mismo. |
| data-owner | Revisar el expediente de datos y tramitar la decisión institucional de publicación/certificación Gold según política. |

**Evidencia aplicable:**

- AI Release Pack consolidado
- Resultado de gate, decisiones verificadas y trazabilidad al release
- Evidencia de readiness operativa y rollback
- Expediente de activo/producto y referencia a decisión/certificación de datos cuando aplica (AI Release Pack solo para IA)

**Punto de revisión / salida:** Definition of Done de release: condiciones canónicas y aprobaciones por tier satisfechas; T0 bloqueado. Fast track no evita aprobación ni pruebas; un merge o pipeline verde no equivale a release autorizado.

**Si hay brechas:** No desplegar la versión pendiente; remediar y repetir gate tras actualizar evidencias.

**Ejemplo (sintético):** El agente de pagos es T2, por lo tanto recibe revisión especializada (security-owner, risk-owner y release-approver); no fast track T3/T4. El ejemplo no aporta evidencia de autorización real.

## Operation — Monitoreo continuo, revisión por señales y backlog

**Entrada:** Release autorizado y observabilidad configurada; owner operativo identificado.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Revisa desempeño, factualidad, costos y fallas según el plan de monitoreo; registra eventos con versión de solución y coordina contención/rollback. |
| data-product-owner | Vigila frescura, contratos, calidad y consumidores; informa cambios de fuentes y dependencias. |
| security-owner | Trata incidentes de permisos, seguridad y privacidad según severidad y procedimiento institucional. |
| risk-owner | Escala incidentes o cambios de autonomía, fuentes, modelo o impacto; vuelve a evaluar riesgo y controles. |
| data-steward | Revisar calidad, SLO, incidencias y cambios, con revalidación por impacto. |

**Evidencia aplicable:**

- Resultados de monitoreo, incidentes y referencias al backlog
- Cambios e impacto por dependencias; evidencia actualizada
- Indicadores DQ, incidencias y evidencia de remediación

**Punto de revisión / salida:** Cada alerta relevante tiene responsable y tratamiento; cambios materiales pasan de nuevo por diseño, validación y gate según impacto. No esperar un sprint para contener un incidente crítico.

**Si hay brechas:** Contener/escalar de acuerdo con plan autorizado; repetir las evaluaciones afectadas.

**Ejemplo (sintético):** Si cambia el contrato Gold de tasa oficial o la cardinalidad de Silver, se abre una tarea de impacto y se invalida evidencia que ya no corresponde al nuevo alcance.

## Retirement — Cierre de producto o capacidad

**Entrada:** Retiro planificado y dependencias identificadas.

| Rol canónico | Actividad |
|---|---|
| ai-system-owner | Planifica transición, confirma consumidores y registra decisión de retiro. |
| data-owner | Define conservación aplicable a datos y evidencias de entrenamiento/release. |
| data-custodian | Revoca identidades, accesos, índices, jobs y recursos autorizados; verifica preservación y eliminación conforme a política. |
| risk-owner | Revisa riesgos del cierre y faltantes de evidencia. |
| data-custodian | Coordinar revocación, archivo y disposición aprobada y preservar evidencia. |

**Evidencia aplicable:**

- Registro de retiro con dependencias, revocaciones y retención
- Cierre de backlog y referencia a expediente preservado
- Evidencia de retiro de datos, revocación, conservación y disposición

**Punto de revisión / salida:** Cerrar el caso cuando no queden dependencias ni accesos sin tratamiento. No borrar expedientes por eliminar un entorno Exploratory.

**Si hay brechas:** Mantener tareas y seguimiento hasta verificar cierre.

**Ejemplo (sintético):** El squad retira el agente y revoca su identidad técnica, conserva evidencia y protege vistas compartidas por otros consumidores.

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

Vía de coordinación rápida para casos de menor riesgo, usando evidencia existente, revisión asíncrona y un expediente único. Propuesta AX, no equivalente a exención de gobierno.

Candidatos: T3, T4.

- Contexto completo y permitido; clasificación efectiva conocida.
- Sin controles aplicables críticos fallidos, sin evidencia pendiente relevante y sin umbrales obligatorios sin aprobar.
- Sin excepción o escalamiento pendiente; cambios materiales vuelven a evaluarse.
- Se mantienen las condiciones y autoridades canónicas de release y la revisión de la versión.

Escalar a revisión especializada/ordinaria o bloquear según la política; T1/T2 no son fast track de bajo riesgo, T0 bloquea.

## Definition of Ready (DoR)

Antes de implementar: ficha/owner, propósito, contexto de riesgo, acceso autorizado, controles por ID y criterios de aceptación. Si falta evidencia, mantener tarea pendiente; experimentación autorizada solo en Exploratory con TTL.

## Definition of Done (DoD)

Para incremento: pruebas reproducibles y evidencia vinculada a la versión, sin ocultar hallazgos. Para release: aplicar todos los gates y decisiones canónicas; no confundir ambos DoD.

## Implementación progresiva

La guía de 90 días organiza adopción: inventario y roles, riesgo y controles, expediente, CI/CD, monitoreo y auditoría. Es un roadmap orientativo, no una obligación de NIST o ISO.

## Ejemplo de revisión abreviada

Asistente informativo A0, impacto 1, sin datos sensibles, decisiones críticas, acciones irreversibles ni uso prohibido: T4 con el pack base. Puede usar revisión asíncrona con resultados existentes; conserva controles y aprobación por los roles del tier.
