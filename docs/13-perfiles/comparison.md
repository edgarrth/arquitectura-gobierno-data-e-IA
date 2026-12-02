# Traditional y Agile: selección del perfil

> Guía operativa propia AX, generada desde `framework/profiles/`. No es una metodología oficial de DAMA, DCAM, ISO ni NIST. No modifica el framework ejecutable; los controles, gates y aprobaciones se resuelven desde el pack efectivo.

[Controles canónicos](../03-risk/ai-controls-catalog.md) · [Riesgo y escalamiento](../03-risk/ai-risk-scoring-matrix.md) · [Roles y aprobaciones](../02-governance/ai-decision-rights-raci.md) · [Arquitectura y acceso](../04-data-governance/access-matrix.md) · [Caso integral de pagos](../examples/payments.md) · [Artefactos](artefactos.md) · [Ciclo de vida de datos](../04-data-governance/data-lifecycle-profiles.md).

Agile es el perfil predeterminado AX. La organización selecciona por contexto operativo; no por deseo de reducir controles. El caso puede declarar `profile: "agile"` o `profile: "traditional"` al ejecutar `framework plan`. Ambos obtienen los mismos riesgos, controles y flujos para el mismo contexto.

| Etapa | Traditional | Agile |
|---|---|---|
| intake | Revisión de alcance y clasificación inicial | Discovery: registrar y clasificar |
| design | Revisión de arquitectura, datos y diseño de controles | Refinement: controles como criterios de aceptación |
| validation | Revisión formal de resultados y suficiencia de evidencia | Build, CI/CD y revisión bajo demanda |
| release | Revisión formal del expediente y decisión institucional | Release gate: AI Release Pack acumulado |
| operation | Revisión periódica y revisión extraordinaria por incidente o cambio | Monitoreo continuo, revisión por señales y backlog |
| retirement | Revisión formal de retiro y preservación de evidencia | Cierre de producto o capacidad |

| Dimensión | Traditional | Agile |
|---|---|---|
| Planificación | Hitos y revisiones formales | Discovery, refinement y backlog |
| Evidencia | Vista de expediente por etapa | Acumulada con CI/CD y revisiones |
| Revisión | Hito y cambio relevante | Por evento y necesidad de riesgo |
| Artefactos | Expediente de datos o AI Release Pack según alcance, vistas por destinatario | Expediente de datos o AI Release Pack según alcance, consolidado |
| Fast track | Coordinación abreviada T3/T4 | Revisión asíncrona T3/T4 |
| Gobierno de datos e IA | Mismas políticas y metadatos | Mismas políticas y metadatos |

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

## Cambiar de perfil

Se cambia el modo de coordinación del trabajo, no la clasificación ni la suficiencia de evidencia. Registrar el cambio en el expediente, reutilizar evidencia vigente para la misma versión y volver a evaluar cambios de alcance. El caso de pagos T2 sigue siendo T2 en ambos perfiles; un caso T4 puede agrupar revisiones sin evitar autorización humana.

[Traditional](traditional.md) · [Agile](agile.md).
