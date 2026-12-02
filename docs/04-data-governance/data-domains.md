# Dominios, glosario y datos críticos

## Organización
Los dominios permiten gobernar significado y responsabilidad, sin confundir dominio de datos con bounded context o Service Domain BIAN. Un mapa AX puede distinguir macrodominio, dominio, subdominio, objeto y elemento cuando aporta claridad; no se exige una profundidad fija. Un producto de datos puede combinar varios objetos y dominios.

| Nivel ilustrativo | Ejemplo |
|---|---|
| Macrodominio | Pagos |
| Dominio | Transacciones |
| Subdominio | Autorizaciones |
| Objeto | Autorización de pago |
| Dato crítico (CDE) | Monto autorizado, moneda, estado |

## Glosario y catálogo
Glosario: significado, sinónimos, definición aprobada, owner. Diccionario: tipo, formato, nulabilidad, restricciones técnicas. Catálogo: referencias de activos, clasificación, fuentes, relaciones y metadatos. El registro vincula los tres conceptos por identificador; no se crea una copia por cada consumidor. El owner define qué datos son críticos por impacto, obligaciones, decisiones y dependencias. El steward mantiene reglas, definiciones y tratamiento de incidencias. `ax-domain-kit` aporta referencias BIAN/DDD, no equivalencias automáticas.

Ejemplo: `authorization_rate` tiene definición de numerador/denominador, filtros y población aprobados. Su valor se consulta desde Gold para reportes oficiales; el detalle subyacente de Silver se expone de forma autorizada para diagnóstico.

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.0 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
