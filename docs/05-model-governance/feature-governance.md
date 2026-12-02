# Features, datasets y reproducibilidad

La definición de una variable de modelo es un contrato funcional, no solo un tipo de dato. Registrar ventana temporal, fuente, fórmula, versión de transformación, disponibilidad al momento de decisión y calidad. Evitar fuga de información temporal o de labels. Un Feature Store es una opción de implementación, no requisito universal.

| Riesgo | Prueba |
|---|---|
| Training-serving skew | Comparar features con iguales entradas y tiempos |
| Leakage | Verificar que no se use información posterior al evento |
| Cambio semántico | Comparar definición, linaje y distribución de la feature |
| Falta de reproducibilidad | Registrar snapshots, dependencias, configuración y semillas cuando aplican |
| Datos sin autorización | Revisar fuente, propósito, minimización y retención |

Ejemplo: la variable `declines_last_7d` cuenta rechazos hasta el momento de autorización, excluyendo eventos futuros. Se versiona la fórmula y se compara contra consultas de referencia. El entrenamiento experimental puede ejecutarse en Exploratory; los snapshots y manifiestos necesarios para reproducir una versión liberada deben conservarse en un registro gobernado, no depender de su TTL. No confundir aprobación de datos para una finalidad con autorización para cualquier entrenamiento.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
