# Gobierno de agentes, herramientas y autonomía

La autonomía es una dimensión del contexto de riesgo. A0 informativo; A1 consulta; A2 recomienda; A3 ejecuta acciones reversibles; A4 acciones críticas/irreversibles. A3 escala al menos a T2 y A4 a T1; usos prohibidos bloquean. El tier también depende de impacto, datos sensibles y efectos financieros/irreversibles. Estas escalas son AX.

| Aspecto | Implementación |
|---|---|
| Registro de herramientas | ID, esquema de argumentos, propósito, efectos, identidad, scope |
| Autorización | Policy engine/gateway independiente del LLM antes de cada acción |
| Límites | Timeout, reintentos, pasos, presupuesto y terminación |
| Memoria | Aislamiento, minimización, TTL y borrado |
| Orquestación | Estados, transiciones, recuperación e idempotencia |
| Observabilidad | Identidad, tool/version, validación, resultado y correlación |
| Acciones críticas | Supervisión y aprobación según riesgo; bloqueo si no hay autoridad |

```mermaid
sequenceDiagram
  participant U as Usuario
  participant A as Agente
  participant G as Gateway de políticas
  participant H as Aprobador
  participant T as Herramienta
  U->>A: Solicitud de análisis
  A->>G: Propuesta de acción y argumentos
  G-->>A: Verificación de identidad, finalidad y scope
  opt Política exige intervención humana
    G->>H: Solicitud acotada a acción y hash
    H-->>G: Decisión autorizada
  end
  G->>T: Ejecutar únicamente si autorizado
  T-->>A: Resultado mínimo permitido
```

Ejemplo: agente de reclamos consulta caso y documentos autorizados, propone una respuesta y no puede ejecutar un reembolso si solo tiene rol de lectura. Un cambio de herramienta o de alcance invalida una aprobación previa. Evaluar Task Completion, Tool Correctness, resultados de autorización, escenarios adversariales y recuperación. Los agentes SQL productivos consultan AI Semantic, no el data lake directamente.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
