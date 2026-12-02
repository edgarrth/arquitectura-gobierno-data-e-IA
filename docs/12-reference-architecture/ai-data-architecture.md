# Arquitectura de datos: Medallion ampliada

Medallion es un patrón de arquitectura, no una norma DAMA o DCAM. Bronze, Silver y Gold son las capas base. Quarantine es una zona de rechazo; AI Semantic y Exploratory son extensiones AX transversales, no fases posteriores a Gold.

```mermaid
flowchart TD
  S[Fuentes] --> B[Bronze: origen]
  B --> SL[Silver: detalle validado]
  B --> Q[Quarantine]
  SL --> Q
  Q -->|Remediar y revalidar| SL
  SL --> G[Gold: productos certificados internamente]
  SL -->|Aprobado para IA| SEM[AI Semantic]
  G -->|Certificado y autorizado| SEM
  DOC[Documentos gobernados] -->|Autorización| SEM
  SL -->|Autorizado| E[Exploratory]
  G -->|Autorizado| E
  EXT[Sintéticos y externos autorizados] --> E
  G --> BI[BI y aplicaciones]
  SEM --> AG[Agentes productivos]
  E --> EXP[Análisis / entrenamiento experimental / PoC]
```

| Zona | Regla de diseño |
|---|---|
| Bronze | Conserva datos de origen y trazabilidad de ingesta; reprocesamiento controlado |
| Silver | Valida, deduplica, normaliza, preserva granularidad; publica rechazos a Quarantine |
| Gold | Productos y métricas preparados para necesidades empresariales; certificación interna y acceso aprobado |
| Quarantine | Remediación y revalidación hacia Silver; sin consumo analítico |
| AI Semantic | Metadatos, vistas y servicios lógicos de lectura desde Silver y Gold autorizados; documentos gobernados para RAG |
| Exploratory | Espacios aislados temporales para análisis y entrenamiento; no son fuentes de consumo productivo |

Ejemplo: eventos de autorización entran a Bronze con identificador, tiempo e integridad. Silver normaliza estados y moneda, separa errores y conserva una fila por intento. Gold publica indicadores por comercio, fecha y moneda. Un agente usa vistas semánticas de Silver para investigar causas de rechazo y Gold para KPI oficial. Exploratory recibe una muestra autorizada para experimentar con predicción de fraude. No se crea una tabla Gold por cada pregunta. No existe flujo directo Exploratory → producción.

Las políticas de acceso por rol/finalidad son las de [la matriz canónica](../04-data-governance/access-matrix.md); una regla allow es elegibilidad, no permiso efectivo. Ver [AI Semantic](ai-semantic.md) y [Exploratory](exploratory.md). El motor valida declaraciones; IAM, catálogo, SQL engine y lifecycle de plataforma ejecutan permisos y TTL.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
