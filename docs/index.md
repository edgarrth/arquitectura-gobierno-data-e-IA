# Arquitectura de gobierno de datos e IA

Framework canónico de políticas, controles y conocimiento para equipos de datos, IA y arquitectura. Una sola rama, dos perfiles de delivery. Versión de conocimiento 1.3.1; reglas ejecutables 1.0.1. La base es candidata hasta aprobación.

## Guía de inicio

- [Marco canónico y precedencia](framework.md)
- [Implementación operativa](implementation.md)

## Estrategia

- [Mandato, alcance y estrategia de gobierno](01-strategy/ai-governance-charter.md)
- [Priorización de iniciativas y valor](01-strategy/ai-investment-prioritization.md)
- [Madurez y plan de mejora](01-strategy/ai-maturity-model.md)
- [Roadmap de implementación en 90 días](01-strategy/ai-roadmap.md)

## Gobierno

- [Instancias de decisión y cadencia](02-governance/ai-council-operating-model.md)
- [Roles y derechos de decisión](02-governance/ai-decision-rights-raci.md)
- [Ética, transparencia y uso responsable](02-governance/ai-ethics-principles.md)
- [Modelo operativo federado y responsabilidades](02-governance/ai-operating-model.md)
- [Política integrada de datos e IA](02-governance/ai-policy.md)
- [Intake y portafolio de datos e IA](02-governance/ai-use-case-intake-process.md)

## Riesgos y controles

- [Catálogo canónico de controles](03-risk/ai-controls-catalog.md)
- [Gestión de riesgos de datos e IA](03-risk/ai-risk-framework.md)
- [Clasificación de solución y matriz de riesgos](03-risk/ai-risk-scoring-matrix.md)
- [Riesgos específicos de GenAI y agentes](03-risk/genai-risk-framework.md)
- [Fuentes, metodología y políticas](03-risk/mapeo-estandares.md)
- [Gestión de riesgo de modelos (MRM)](03-risk/model-risk-management.md)

## Gobierno de datos

- [Arquitectura, flujos y acceso canónicos](04-data-governance/access-matrix.md)
- [Certificación interna y publicación de datos](04-data-governance/data-certification.md)
- [Dominios, glosario y datos críticos](04-data-governance/data-domains.md)
- [Correspondencia de la metodología con ax-data-gov](04-data-governance/data-gov-skill-operations.md)
- [Indicadores operativos de gobierno de datos](04-data-governance/data-governance-kpis.md)
- [Estrategia y modelo operativo de gobierno de datos](04-data-governance/data-governance-strategy.md)
- [Ciclo de vida de datos: Traditional y Agile](04-data-governance/data-lifecycle-profiles.md)
- [Linaje y análisis de impacto](04-data-governance/data-lineage-standard.md)
- [Onboarding y registro de activos de datos](04-data-governance/data-onboarding.md)
- [Política de uso y protección de datos](04-data-governance/data-policy-for-ai.md)
- [Productos y contratos de datos](04-data-governance/data-products-contracts.md)
- [Calidad de datos: reglas y medición](04-data-governance/data-quality-framework.md)
- [Retención, archivo, disposición y ciclo de vida de datos](04-data-governance/data-retention-lifecycle.md)
- [Registro de activos y metadatos](04-data-governance/dataset-registry.md)
- [Gobierno de datos maestros y de referencia (MDM/RDM)](04-data-governance/master-reference-data.md)
- [Privacidad y protección de datos sensibles](04-data-governance/pii-protection-standard.md)
- [Incidencias de calidad y remediación](04-data-governance/quality-remediation.md)

## Gobierno de modelos

- [Equidad y evaluación de sesgos](05-model-governance/bias-fairness-standard.md)
- [Explicabilidad y transparencia](05-model-governance/explainability-standard.md)
- [Features, datasets y reproducibilidad](05-model-governance/feature-governance.md)
- [Ciclo de vida de modelos y soluciones IA](05-model-governance/model-lifecycle.md)
- [Registro de sistemas, modelos y componentes](05-model-governance/model-registry.md)
- [Validación de modelos y criterios de liberación](05-model-governance/model-validation.md)

## GenAI y agentes

- [Gobierno de agentes, herramientas y autonomía](06-genai-agent-governance/agent-governance.md)
- [Guardrails y controles de ejecución](06-genai-agent-governance/guardrails-standard.md)
- [Supervisión humana y segregación de funciones](06-genai-agent-governance/human-in-the-loop.md)
- [Evaluación de LLM, RAG, SQL y agentes](06-genai-agent-governance/llm-evaluation-standard.md)
- [Gobierno de LLM e IA generativa](06-genai-agent-governance/llm-governance.md)
- [Gobierno de prompts y configuración](06-genai-agent-governance/prompt-governance.md)
- [Gobierno de RAG y conocimiento autorizado](06-genai-agent-governance/rag-governance.md)

## Seguridad

- [Seguridad de sistemas IA](07-security/ai-security-standard.md)
- [Inyección de instrucciones y pruebas adversariales](07-security/prompt-injection-controls.md)
- [Identidades, secretos y llaves](07-security/secrets-and-keys.md)
- [Evaluación de proveedores y componentes de terceros](07-security/third-party-ai-security.md)

## ModelOps y operación

- [Costos de datos e IA (FinOps)](08-modelops/ai-finops.md)
- [Drift, estabilidad y reentrenamiento](08-modelops/drift-management.md)
- [ModelOps, LLMOps y Agentes en operación](08-modelops/llmops-standard.md)
- [Despliegue, cambios y rollback](08-modelops/model-deployment-standard.md)
- [Monitoreo y señales de degradación](08-modelops/monitoring-standard.md)
- [SLO, SLA y presupuesto de error](08-modelops/slos-slas.md)

## Auditoría y cumplimiento

- [Incidentes de datos e IA y runbook](09-audit-compliance/ai-incident-management.md)
- [Auditoría de gobierno de datos e IA](09-audit-compliance/audit-framework.md)
- [Evidencia, excepciones y AI Release Pack](09-audit-compliance/evidence-requirements.md)
- [Aplicabilidad normativa y contractual](09-audit-compliance/regulatory-mapping.md)

## Indicadores y valor

- [Indicadores de gobierno y calidad](10-kpis/ai-kpis.md)
- [Dashboard de gobierno y seguimiento](10-kpis/governance-dashboard.md)
- [Valor, costos y beneficios realizados](10-kpis/value-realization.md)

## Arquitecturas de referencia

- [Arquitectura de datos: Medallion ampliada](12-reference-architecture/ai-data-architecture.md)
- [Arquitectura de referencia de soluciones IA](12-reference-architecture/ai-reference-architecture.md)
- [AI Semantic: contexto y acceso aprobado para IA](12-reference-architecture/ai-semantic.md)
- [Exploratory: experimentación y entrenamiento temporal](12-reference-architecture/exploratory.md)
- [Arquitectura GenAI, RAG y agentes](12-reference-architecture/genai-reference-architecture.md)
- [Arquitectura de entrenamiento, serving y ModelOps](12-reference-architecture/modelops-architecture.md)

## Perfiles y artefactos

- [Perfil Agile: gobierno integrado al delivery](13-perfiles/agile.md)
- [Artefactos operativos: generar solo lo aplicable](13-perfiles/artefactos.md)
- [Traditional y Agile: selección del perfil](13-perfiles/comparison.md)
- [Perfiles de implementación](13-perfiles/index.md)
- [Perfil Traditional: revisiones formales por etapa](13-perfiles/traditional.md)

## Ejemplo integrado

- [Ejemplo integral: gobierno de pagos y agente SQL](examples/payments.md)
