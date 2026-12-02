# AI Semantic: contexto y acceso aprobado para IA

AI Semantic es la capa principalmente lógica para consultas en lenguaje natural y consumo de información aprobada. Las fuentes estructuradas son Silver y Gold. Priorizar Gold para KPI y definiciones oficiales, Silver para detalle y consultas dinámicas; ambos requieren autorización vigente para IA. Gold no es prerrequisito de cada activo Silver. Los documentos gobernados son otra fuente permitida para RAG. Bronze, Quarantine y Exploratory no son fuentes productivas de agentes.

| Metadato | Finalidad | Ejemplo |
|---|---|---|
| ID, origen, versión, hash | Trazabilidad | silver.payment_transactions |
| Vista semántica | Única superficie SQL autorizada | ai_semantic.transactions |
| Descripción, sinónimos y términos | Interpretar lenguaje natural | pagos, operaciones, consumos |
| Granularidad, clave | Evitar doble conteo | un intento de autorización por ID |
| Columnas y valores | Tipos, moneda, estado y campos permitidos | APPROVED / DECLINED |
| Relaciones y cardinalidad | Joins válidos | merchant_id many-to-one |
| Métricas y filtros | Fórmula certificada, universo y tiempo | sum(approved)/sum(attempts) |
| Seguridad | Identidad, finalidad, filtros y autorización | solo lectura por comercio |
| Frescura y linaje | Vigencia, dependencias y revisión | referencia al catálogo |

```mermaid
sequenceDiagram
  participant U as Usuario
  participant A as Agente SQL
  participant C as Catálogo semántico
  participant P as Gateway de consulta
  participant D as Motor SQL
  U->>A: Pregunta de negocio
  A->>C: Metadatos pertinentes según identidad y propósito
  C-->>A: Vistas, columnas, relaciones, métricas aprobadas
  A->>P: Consulta propuesta
  P->>P: Parseo del dialecto, allowlist, límites y permisos
  P->>D: Consulta con identidad y filtros efectivos
  D-->>P: Resultado autorizado
  P-->>A: Resultado y fuentes
  A-->>U: Respuesta con alcance y fecha
```

No cargar todo el catálogo en cada prompt. `semantic-context` recupera metadatos autorizados en alcance declarado; el gateway verifica de nuevo permisos efectivos. Reutilizar glosario y catálogo existentes mediante referencias. SQL debe limitarse a vistas, columnas, relaciones y operaciones aprobadas: un SELECT puede contener efectos o funciones peligrosas según dialecto. Validar AST, parámetros, permisos de filas/columnas, timeout, límites de filas/costo y evitar joins que cambien cardinalidad. No confiar únicamente en regex, prompts o validación estática. No permitir escritura por el canal analítico.

Ejemplo: "¿Cuál fue la tasa oficial de autorización?" usa Gold; "¿Qué operaciones fallaron por timeout?" usa Silver autorizado. Combinar ambas fuentes solo por relaciones y granularidad aprobadas. La autorización se liga al hash del activo y vence según política; cambios de esquema, fuente, fórmula, permiso o calidad exigen revisar y repetir pruebas. Las vistas materializadas son opcionales por rendimiento; no replicar todo el lake.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
