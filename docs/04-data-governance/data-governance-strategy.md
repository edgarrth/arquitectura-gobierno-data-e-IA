# Estrategia y modelo operativo de gobierno de datos

> Guía de implementación AX (candidata). DAMA-DMBOK aporta dominios de gestión; ISO/IEC 38505-1 orienta gobierno; DCAM capacidades y CDMC controles cloud. Esta secuencia, indicadores y responsabilidades operativas son síntesis AX; no equivalen a evaluación o certificación de dichos marcos.

## Mandato y objetivos

Gobierno decide quién puede decidir sobre datos, con qué finalidad y condiciones; gestión implementa decisiones. El sponsor fija mandato, prioridades y autoridad; el gobierno federado mantiene políticas comunes y delega responsabilidad por dominio. La arquitectura prescribe patrones; ingeniería implementa y opera; BI y ciencia de datos consumen según autorización. El gobierno no se reduce a un catálogo ni a las soluciones IA. Cubrir también reporting, interfaces operacionales, datos maestros, intercambio externo y datos archivados.

| Paso | Cómo ejecutarlo | Evidencia que ya existe o se actualiza |
|---|---|---|
| Mandato | Delimitar objetivos, dominios, activos, recursos y autoridad de decisión; identificar obligaciones reales | Política/mandato institucional y responsables |
| Diagnóstico | Inventariar fuentes, decisiones críticas, incidencias y brechas; distinguir evidencia de percepción | Catálogo, mapa de capacidades y brechas |
| Priorización | Valorar impacto de negocio, exposición, criticidad, demanda y esfuerzo; acordar orden en portafolio | Roadmap y backlog aprobados |
| Diseño operativo | Nombrar owner y steward por dominio; acordar responsabilidades de custodia, publicación, soporte, seguridad y escalamiento | Roles del catálogo, matriz de decisiones |
| Implementación | Onboarding, contratos cuando corresponda, calidad, linaje, acceso y certificación; automatizar controles según plataforma | Activos, reglas, evidencias y registros de decisiones |
| Seguimiento | Revisar indicadores, incidentes, costos, excepciones y dependencias; resolver decisiones no delegadas | Dashboard y backlog de remediación |

## Derechos de decisión

| Decisión | Quién decide / coordina | Quién ejecuta y aporta evidencia |
|---|---|---|
| Definición de negocio y CDE | Data Owner con Data Steward | Steward registra términos, reglas y referencias |
| Finalidad, consumo, acceso | Data Owner y autoridad de seguridad según política | Custodio/plataforma implementa permisos, registra prueba efectiva |
| Arquitectura y flujos | Responsables institucionales de arquitectura con gobierno | Ingeniería aplica patrón y captura linaje |
| Calidad y SLO | Owner y consumidores acuerdan; steward coordina | Ingeniería opera pruebas y remedia; consumidor valida aptitud |
| Producto/Gold | Data Product Owner/owner y autoridad de publicación designada | Ingeniería prepara evidencia; revisión independiente cuando aplique |
| Excepción/riesgo | Autoridad de riesgos o decisión definida en política | Responsable de control aporta compensación y vigencia |

Los roles efectivos se consultan en [roles canónicos](../02-governance/ai-decision-rights-raci.md). Sponsor, arquitectura y comités son funciones institucionales, no nuevos IDs del motor. No asignar a un custodio técnico la propiedad del significado. Si dos dominios discrepan sobre un término, elevar al foro designado y conservar ambas definiciones con contexto hasta decisión.

## Ejecución incremental

Ejemplo sintético: priorizar Pagos por impacto en liquidación y reporting; acordar ownership de Transacciones, 3 CDE (identificador, monto, moneda), inventariar fuentes y consumidores; implementar validación y cuarentena en Silver, KPI certificado en Gold, y acceso a detalle solamente autorizado. En el siguiente incremento cubrir conciliación y datos maestros. No declarar madurez por haber creado un catálogo. Usar [roadmap](../01-strategy/ai-roadmap.md), [indicadores de datos](data-governance-kpis.md) y [perfiles](../13-perfiles/index.md).
