# Implementación operativa

## Datos

Medallion: Bronze conserva origen; Silver valida y estandariza; Gold publica productos y métricas certificados internamente. Quarantine aísla rechazos; no es una zona de consumo. Las extensiones AX `ai_semantic` y `exploratory` se alimentan de Silver y Gold autorizados, no son etapas obligatorias después de Gold. Los repositorios documentales gobernados pueden alimentar RAG. Exploratory admite también datos sintéticos/externos autorizados.

AI Semantic es principalmente lógica: vistas o servicios de solo lectura, columnas permitidas, granularidad, términos, relaciones y cardinalidad, métricas, finalidad, linaje y referencias de política. Gold es preferente para KPI oficial; Silver para detalle y consultas dinámicas. Usar solo metadatos relevantes; validar SQL mediante parser del dialecto, allowlist de operaciones/objetos y política real de filas/columnas en motor o gateway; no confiar en el prompt. No acceso productivo a Bronze, Quarantine ni Exploratory. La autorización de publicación se vincula al hash del activo y a su vigencia; cambios requieren revisión. Los checks locales verifican consistencia de las declaraciones, no el enforcement productivo.

Exploratory: dueño, propósito, linaje, expiración y política de eliminación; 30 días análisis/PoC, 90 entrenamiento/investigación por defecto AX, ajustable con requisitos legales. Sin consumo productivo. Si se promueve un modelo, preservar evidencia/dataset/artefactos necesarios en registro gobernado, no en el área temporal. Plataforma aplica TTL; el motor informa vencimientos.

Calidad: medir checks elegibles, evaluados y fallidos; proporción simple por checks, ácida por unión de filas afectadas, ponderada por pesos aprobados (métodos operativos AX). No sumar infracciones para calcular calidad ácida. Mostrar cobertura, faltantes y fallas críticas. Incidencias tienen owner, impacto, causa, acción y verificación. No interpretar calidad como cumplimiento global.

## IA

Registrar ficha de sistema, contexto de riesgo, fuentes y componentes versionados (modelo, prompts, memoria, herramientas, orquestación, guardrails y supervisión cuando aplican). Determinar controles según caso; separar entrenamiento, inferencia y datasets de evaluación. Para agentes productivos, acceso a datos corporativos por AI Semantic. Guardrails y HITL se implementan en la solución, no en este repositorio. El AI Release Pack reúne controles, riesgos, resultados y evidencias; no inventar aprobaciones. Reusar resultados de auditoría y seguridad y métricas compartidas. Las vistas Traditional y Agile cambian el delivery, no la suficiencia de evidencia.

## Selección del perfil operativo

Consultar [Traditional y Agile](13-perfiles/index.md): misma evaluación de riesgos, controles y gates; revisiones formales por etapa o evidencia continua en delivery. La clasificación efectiva determina las autoridades, no la modalidad. Fast track es coordinación abreviada, no dispensa de controles.

## Operación de las skills

`framework plan` genera requisitos candidatos por activo y flujos permitidos, vinculados a la versión y hash; cada skill aplica sus responsabilidades. `ax-data-gov` congela el pack en nuevos expedientes y ofrece `semantic-check`, `semantic-context`, `exploratory-check`, `dependency-impact`, `quality-weighted`, `data-authorization`, `release-pack`. Evaluaciones previas conservan su alcance; no se reutilizan aprobaciones contra otra versión. Usar `framework import/diff/validate/activate/rollback` con JSON revisado. No es necesario mantener formatos obsoletos.

## Gobierno integral de datos

Consultar [estrategia y modelo operativo](04-data-governance/data-governance-strategy.md), [onboarding](04-data-governance/data-onboarding.md), [certificación](04-data-governance/data-certification.md), [MDM/RDM](04-data-governance/master-reference-data.md), [retención](04-data-governance/data-retention-lifecycle.md), [indicadores](04-data-governance/data-governance-kpis.md), [ciclo de vida y perfiles](04-data-governance/data-lifecycle-profiles.md) y [correspondencia con operaciones de ax-data-gov](04-data-governance/data-gov-skill-operations.md). El expediente de datos es distinto del AI Release Pack; no asignar tiers IA a datos puros.
