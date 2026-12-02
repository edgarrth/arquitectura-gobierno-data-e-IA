# Gestión de riesgos de datos e IA

## Referencias y proceso
ISO 31000 e ISO/IEC 23894 orientan identificar, analizar, evaluar, tratar y monitorear riesgos. NIST AI RMF organiza prácticas en Govern, Map, Measure, Manage. El presente motor usa escalas AX: no son fórmulas oficiales. Clasificar la solución (impacto y autonomía) y evaluar sus riesgos individuales (probabilidad × impacto) son actividades distintas.

| Función | Aplicación |
|---|---|
| Govern | Política, roles, criterios, autoridades y evidencias |
| Map | Contexto, afectados, límites, datos, proveedores y usos |
| Measure | Evaluaciones de desempeño, calidad, seguridad y riesgos |
| Manage | Tratamiento, liberación, monitoreo, respuesta y retiro |

## Registro y tratamiento
Registrar peligro/causa, evento, consecuencia, activos afectados, probabilidad, impacto, controles existentes, acciones, owner y riesgo residual. Aceptación por actor autorizado con alcance y vigencia. El tier no desciende automáticamente por un buen promedio de métricas. El riesgo residual debe reevaluarse con evidencia efectiva, no con un factor de descuento arbitrario.

Ejemplo: un agente SQL de pagos podría revelar detalles de otro comercio. Causa: fallo de aislamiento. Riesgo inherente P=3, I=5 (15, alto con matriz AX). Tratamiento: autorización por comercio aplicada por motor, vistas restringidas, pruebas negativas; después de evidencia se reevalúa probabilidad. No dar por mitigado con un prompt.

[Escalas y clasificación canónicas](ai-risk-scoring-matrix.md). [Catálogo de controles](ai-controls-catalog.md).

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
