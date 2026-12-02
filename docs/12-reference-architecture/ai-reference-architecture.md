# Arquitectura de referencia de soluciones IA

La arquitectura es agnóstica a proveedor. Seleccionar componentes por caso y riesgo, no por una lista obligatoria de tecnologías. Separar identidad, datos, ejecución, observabilidad y gobierno. El registro de gobierno no es una frontera de seguridad.

```mermaid
flowchart TD
  U[Canales y usuarios] --> GW[API y autorización]
  GW --> APP[Aplicación / orquestador]
  APP --> MODEL[Modelo o proveedor]
  APP --> TG[Gateway de herramientas y políticas]
  TG --> SEM[AI Semantic]
  TG --> SYS[Sistemas de negocio autorizados]
  TG --> H[HITL si aplica]
  APP --> OBS[Observabilidad minimizada]
  GOV[Registro y AI Release Pack] -.-> APP
  OBS --> GOV
```

| Componente | Decisión de arquitectura |
|---|---|
| Aplicación | Caso de uso, límites, estado y contratos |
| Identidad y políticas | Validación de identidad y propósito fuera del modelo |
| Modelo | Versión, evaluación, residencia y fallback |
| Datos | Orígenes, vistas autorizadas, linaje y calidad |
| Herramientas | Efectos, permisos, validación e idempotencia |
| Operación | Telemetría, SLO, recuperación y costos |

`ax-arch-kit` diseña y representa flujos; `ax-adr-kit` registra alternativas y decisiones; `ax-create-proj` implementa y prueba. El ADR referencia las políticas aplicables, no redefine el framework. Para fraude, la arquitectura incluye pipeline de entrenamiento separado, serving versionado y decisión de negocio autorizada. Para agentes, limitar herramientas y probar bloqueos. No confundir almacenamiento operativo de conversaciones, caché o vector store con AI Semantic empresarial.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
