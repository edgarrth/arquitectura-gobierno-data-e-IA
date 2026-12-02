# Modelo operativo federado y responsabilidades

## Modelo
ISO/IEC 38505-1 y DAMA orientan el gobierno de datos; ISO/IEC 42001 y NIST AI RMF orientan las responsabilidades de IA. Los nombres de roles del pack son una implementación AX. Una persona puede cumplir varios roles si no se viola segregación de funciones.

```mermaid
flowchart TD
  DIR[Dirección / comité competente] --> GOV[Gobierno de datos e IA]
  GOV --> DO[Owners y stewards por dominio]
  GOV --> R[Riesgos, seguridad y validación independiente]
  DO --> SQ[Squads de datos y producto]
  SQ --> PL[Plataforma y operación]
  R --> REL[Autoridad de release]
  PL --> REL
  REL --> AU[Auditoría y mejora]
```

## Responsabilidad operativa
| Modelo | Uso |
|---|---|
| Centralizado | Baja madurez, especialistas escasos, decisiones agrupadas |
| Federado (default AX) | Estándares comunes y ejecución por dominios |
| Descentralizado | Autonomía de dominios con responsabilidad y controles comunes |

Los roles canónicos se detallan en [Roles y derechos de decisión](ai-decision-rights-raci.md). La dirección define qué áreas o comités ejercen estos roles; no se presume un organigrama obligatorio. Gobierno no desarrolla ni se autoaprueba. Seguridad y riesgos verifican el alcance requerido, auditoría mantiene independencia.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
