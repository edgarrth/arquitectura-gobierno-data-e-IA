# Gobierno de LLM e IA generativa

Registrar proveedor, modelo/versión, propósito, restricciones, modalidad de ejecución, parámetros, entradas autorizadas, responsables, límites de tokens/costo, y comportamiento de fallback. Diferenciar proveedor de modelo, aplicación y herramienta. La aprobación del proveedor no implica que cada uso esté autorizado.

| Uso | Riesgo característico | Prueba útil |
|---|---|---|
| Resumen interno | Omisiones y fuga de datos | Comparar contenido, DLP |
| Copiloto de reclamos | Confabulación y fuentes vencidas | Grounding, abstención y escalamiento |
| Generación de código | Inyección y dependencias inseguras | Tests, revisión y SAST |
| Agente con herramientas | Acciones fuera de finalidad | Autorización y casos negativos |

Las configuraciones como temperatura o ventana de contexto son parte de la versión de solución. Las instrucciones del LLM no son una frontera de seguridad. Evaluar cambios de proveedor/modelo, contrato, tratamiento de datos y transferencias. Las capacidades determinísticas se calculan con scripts, no con inferencias del LLM. AI-GEN-01 y los demás controles canónicos orientan el expediente.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
