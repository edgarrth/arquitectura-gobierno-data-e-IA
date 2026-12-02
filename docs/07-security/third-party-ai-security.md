# Evaluación de proveedores y componentes de terceros

Registrar qué servicio o modelo se usa, versión o identificador, finalidad, regiones, datos enviados, contrato, retención, subprocesadores, disponibilidad, cambios, riesgos de dependencia y reversibilidad. Verificar requisitos legales/contractuales según entidad; no asumir que un proveedor certificado cubre el caso de uso.

| Tema | Evidencia para revisión |
|---|---|
| Datos | Condiciones de uso, no entrenamiento no autorizado, retención y transferencias |
| Seguridad | Evaluaciones aplicables, acceso, incidentes y responsabilidad compartida |
| Modelo | Límites, cambios de versión, evaluación propia |
| Operación | Disponibilidad, fallback, costos y plan de salida |
| Legal | Alcance de contrato y revisión de obligaciones |

Ejemplo: antes de usar un LLM remoto para reclamos, minimizar datos, validar condiciones del servicio y probar con corpus sintético. Si cambia la versión, ejecutar pruebas de regresión, revisar dependencias y mantener alternativa cuando resulte necesario. Reusar RFP y revisión de propuestas; la evaluación de proveedor es insumo del AI Release Pack, no un documento redundante.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
