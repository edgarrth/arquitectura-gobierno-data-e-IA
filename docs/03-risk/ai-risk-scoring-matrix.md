# Clasificación de solución y matriz de riesgos

> Generado desde `framework/framework.json` (v1.0.1); hash `1ac311ba45508cee6b2711e4aad759bf0799be6d1f72dd249cb306eb9c58854e`. Pack candidato: no implica aprobación ni certificación. No editar tablas manualmente.

Métodos AX; no son fórmulas oficiales de ISO, NIST ni DAMA. El tier de solución y el score de riesgo individual son distintos. Si falta contexto, el tier queda sin determinar, salvo un uso prohibido que bloquea. Se elige el tier más restrictivo de base y escalamiento.

## Tiers

| Tier | Tratamiento |
|---|---|
| T0 | Prohibido: bloqueado |
| T1 | Crítico: validación independiente y aprobación reforzada |
| T2 | Alto: revisión especializada |
| T3 | Medio: revisión proporcional |
| T4 | Bajo: registro y controles aplicables |

## Impacto y tier base

| Impacto | Descripción | Tier base |
|---|---|---|
| 1 | menor | T4 |
| 2 | limitado | T3 |
| 3 | significativo | T3 |
| 4 | alto | T2 |
| 5 | crítico | T1 |

## Autonomía

| Nivel | Descripción |
|---|---|
| A0 | informativo |
| A1 | consulta |
| A2 | recomienda |
| A3 | acciones reversibles |
| A4 | acciones críticas/irreversibles |

## Escalamientos

| Campo | Condición | Tier |
|---|---|---|
| prohibited_use | true | T0 |
| critical_financial_decision | true | T1 |
| irreversible_action | true | T1 |
| autonomy_level | ["A3"] | T2 |
| autonomy_level | "A4" | T1 |
| sensitive_data | true | T2 |

Contexto requerido: impact, autonomy_level, sensitive_data, critical_financial_decision, irreversible_action, prohibited_use.

## Riesgo individual

Probabilidad × impacto. Evaluar riesgo inherente y residual por separado con evidencia; no reducir el score por un factor arbitrario.

| Probabilidad | Descripción |
|---|---|
| 1 | raro |
| 2 | improbable |
| 3 | posible |
| 4 | probable |
| 5 | frecuente |

| P / I | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | low | low | low | low | medium |
| 2 | low | low | medium | medium | high |
| 3 | low | medium | medium | high | high |
| 4 | low | medium | high | high | critical |
| 5 | medium | high | high | critical | critical |

| P × I máximo | Calificación |
|---|---|
| 4 | low |
| 9 | medium |
| 16 | high |
| 25 | critical |

Ejemplo: impacto 3, A1, datos sensibles, sin acción irreversible ni decisión financiera crítica ni uso prohibido: base T3, efectivo T2. P=3 e I=5 en un riesgo individual: score 15, alto.
