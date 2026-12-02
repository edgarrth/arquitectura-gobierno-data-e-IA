# Despliegue, cambios y rollback

Separar desarrollo, validación y producción según riesgo. La versión liberada referencia artefacto, modelo, prompt, configuración, datos y evidencia. El pipeline verifica controles aplicables, no sustituye la autorización institucional.

| Estrategia | Uso | Condición |
|---|---|---|
| Shadow | Evaluar sin afectar decisiones | Resultados no usados como decisión productiva |
| Canary | Exposición gradual | Segmento autorizado, criterios de detención |
| Blue/green | Cambio entre versiones | Compatibilidad y reversión probadas |
| Batch | Procesamiento periódico | Control de ventana, inputs, salida y reconciliación |

Ejemplo: modelo de fraude candidato opera en shadow; se compara contra línea base. Antes de canary se verifican impactos, aprobación y fallback. Un rollback usa versión previamente aprobada solo si su autorización, dependencias y seguridad siguen vigentes. No automatizar una acción irreversible por una métrica aislada. Registrar cambio, plan, evidencia, autoridad y resultado.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
