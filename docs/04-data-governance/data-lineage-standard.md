# Linaje y análisis de impacto

Mantener linaje de sistemas fuente a Bronze, Silver, Gold, AI Semantic, entrenamiento y resultados. Vincular IDs, versión de esquema, transformaciones, ejecución, dependencias y propietario. OpenLineage aporta una especificación técnica de eventos; su uso no es obligatorio ni sustituye linaje de negocio.

```mermaid
flowchart LR
  S[Switch de pagos] --> B[Bronze]
  B --> SL[Silver transacciones]
  SL --> G[Gold KPI]
  SL --> SEM[AI Semantic]
  G --> SEM
  SEM --> A[Agente SQL]
  SL --> E[Exploratory]
  E --> M[Modelo candidato]
```

| Cambio | Impacto que investigar |
|---|---|
| Cambio de columna o tipo | Contratos, vistas, consultas generadas |
| Definición de KPI | Gold, métricas semánticas y reportes |
| Pérdida de autorización o calidad | Publicaciones semánticas y agentes |
| Transformación de feature | Entrenamiento, inferencia y validación |
| Documento sustituido | Índices RAG, respuestas y caché |

El motor local `dependency_impact` identifica dependientes registrados transitivamente; no descubre dependencias no declaradas. Completar linaje en plataforma, revisar impacto y repetir pruebas antes de publicar. Para RAG vincular documento, versión, fragmento, embedding, índice y respuesta sin registrar datos sensibles innecesarios.

## Captura, cobertura y cambio

Distinguir linaje de diseño (dependencias declaradas en SQL, DAG, contrato) de ejecución (job, run ID, inicio/fin y datasets de entrada/salida). Vincular ambos con namespace, ID/versión, columna cuando sea conocida, transformación, evidencia y fecha. Un diagrama no prueba ejecución ni linaje a nivel campo. dbt manifest y eventos OpenLineage importados son subconjuntos; marcar nodos, relaciones y versiones ausentes. Conservar historial de cambios y revisar dependencias transitivas antes de retirar, cambiar tipo, semántica, permisos, retención o calidad.

Ejemplo: cambio de `currency` en Silver afecta Gold `merchant_daily_kpis`, vistas AI Semantic, reporte BI y agente SQL. Consultar catálogo y grafo de dependencias; si no hay consumidor declarado no concluir que no existe; pedir confirmación a productor/consumidores. Registrar controles a repetir, probar compatibilidad y reautorizar cuando aplique. `dependency-impact` solo recorre dependencias registradas; no inspecciona sistemas ni descubre código no importado.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
