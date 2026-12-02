# Arquitectura de entrenamiento, serving y ModelOps

```mermaid
flowchart TD
  S[Silver / Gold autorizados] --> E[Exploratory experimental]
  E --> TR[Pipeline de entrenamiento]
  TR --> VAL[Validación independiente del entrenamiento]
  VAL --> REG[Registro gobernado de artefactos]
  REG --> G[Gate de release y aprobación]
  G --> SERV[Serving versionado]
  PROD[Features productivas aprobadas] --> SERV
  SERV --> MON[Monitoreo y drift]
  MON --> CH[Revisión de cambio / reentrenamiento]
  CH --> TR
```

Separar ejecución de entrenamiento e inferencia, permisos, dependencias, dataset de evaluación y artefactos. El pipeline de entrenamiento puede partir de datos exploratorios autorizados, pero debe preservar versiones/snapshots reproducibles aprobados antes de liberar. La validación verifica calidad, leakage, paridad, robustez, desempeño y riesgos. El registro contiene artefactos, manifest y evidencia; el serving usa únicamente versiones aprobadas y fuentes productivas autorizadas. No existe promoción automática por mejora de una métrica. El rollback usa una versión válida según política y pruebas. Los modelos de terceros requieren un registro de versión/configuración y evaluación propia, aunque no exista entrenamiento interno.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
