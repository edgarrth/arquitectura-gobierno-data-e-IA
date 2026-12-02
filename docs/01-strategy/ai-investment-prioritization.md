# Priorización de iniciativas y valor

## Decidir qué iniciativas financiar
Separar elegibilidad de prioridad. Un uso prohibido, sin finalidad legítima o sin datos autorizados no se compensa con ROI alto. Los casos incompletos pasan a discovery para resolver los faltantes. Después, priorizar valor, factibilidad, urgencia, reducción de riesgo, capacidad operativa y reutilización. `ax-tech-strategy` es el motor de priorización; no existe otra fórmula ponderada dentro de este framework.

| Iniciativa ilustrativa | Valor esperado | Condición previa | Evidencia para decisión |
|---|---|---|---|
| Fraude transaccional | Pérdidas evitadas | Labels y backtesting temporal | Recall, FPR, pérdida neta |
| Copiloto de reclamos | Menor AHT sin degradar calidad | Fuentes vigentes y revisión de respuesta | AHT, errores, groundedness |
| Agente SQL de pagos | Menos tiempo de análisis | AI Semantic autorizado | Exactitud SQL, costo por consulta |
| Datos críticos de comercios | Reducir conciliaciones manuales | Owner y reglas de calidad | Cobertura, incidencias |

Estimar costo total de construcción, operación, revisión humana, seguridad y remediación; comparar beneficio incremental frente a línea base. Registrar hipótesis, incertidumbre y owner. `ax-finops` calcula costos y `ax-project-kit` estima implementación. Ninguno aprueba riesgo.

## Cartera
Usar un único registro de casos, con dependencia a productos de datos, tier efectivo, estado, beneficio esperado/realizado y brechas. Reevaluar prioridad al cambiar datos, modelo, proveedor, incidentes o objetivos. No mantener una segunda hoja de cartera solo para IA.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
