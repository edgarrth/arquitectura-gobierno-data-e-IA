# Intake y portafolio de datos e IA

Registrar el caso una vez y mantenerlo durante todo el ciclo. El intake alimenta la AI System Card, la evaluación de riesgo y el backlog. No se requieren tres fichas redundantes. En Agile se completa durante discovery y refinement; en Traditional durante revisiones formales.

| Información | Ejemplo pagos |
|---|---|
| Identificador y finalidad | agent-payments: analizar autorizaciones |
| Dominio, owner y usuario | Pagos; responsable institucional; analistas |
| Decisión/acción | Consultas informativas de solo lectura |
| Tipo y autonomía | sql-agent, A1 |
| Datos y accesos | Vistas AI Semantic; sin acceso directo a Silver o Gold |
| Impacto y contexto de riesgo | Impacto 3, datos sensibles sí, sin acción irreversible |
| Valor y criterio de éxito | Menos tiempo, exactitud contra SQL de referencia |
| Restricciones | No exportar datos restringidos, límites de ejecución |

```mermaid
flowchart LR
  I[Intake] --> R[Contexto de riesgo]
  R --> C{Completo y permitido?}
  C -->|No| P[Completar o bloquear]
  C -->|Sí| B[Backlog]
  B --> E[Evidencia durante delivery]
  E --> G[Release Gate]
```

Si hay información faltante no asignar un tier ficticio. Las aprobaciones definitivas corresponden al ciclo de release. El registro de datos se vincula a la ficha, sin duplicar su catálogo. El backlog de Jira u otra herramienta puede referenciar estos registros.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
