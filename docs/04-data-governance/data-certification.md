# Certificación interna y publicación de datos

> Certificación de activos AX: decisión institucional de aptitud para finalidades identificadas; no certificación ISO ni acreditación regulatoria. Gold exige certificación vigente según el pack. Silver no se convierte automáticamente en Gold ni queda autorizado para IA por superar calidad.

## Procedimiento

1. Definir activo/versión, granularidad, consumidores, CDE, propósito y owner; identificar contratos y cambios desde revisión anterior.
2. Obtener controles aplicables mediante el pack efectivo. En catálogo vincular reglas, datos fuente, linaje, clasificación, autorización de acceso, retención, SLO y resultados con cobertura.
3. Revisar calidad por regla, reconciliación del KPI con fuente autorizada, pruebas de compatibilidad y controles efectivos de acceso. Los umbrales y tolerancias deben estar aprobados; ninguna puntuación sustituye un requisito crítico.
4. Verificar evidencia vigente ligada al hash del activo/pack, responsables y tratamiento de faltantes. Un resultado técnico favorable solo habilita revisión. Excepciones deben ser permitidas, compensadas, aprobadas y vigentes; no alteran la evidencia original.
5. Registrar la decisión humana con referencia, identidad/autoridad comprobada fuera de la skill, propósito, versión, vigencia y alcance. Publicar únicamente a consumidores autorizados; catalogar la referencia `certification_ref` y conservar expediente. Revisar vigencia antes de consumo y ante cambios.
6. Si falla control, se vence autorización, cambia definición o fuente o aparece incidente material, contener según política; determinar impacto, revalidar y registrar nueva decisión. No reutilizar una certificación para una versión modificada.

| Estado conceptual (no nuevos enums de CLI) | Tratamiento |
|---|---|
| Borrador / evaluando | No exponer como oficial; faltantes explícitos |
| Elegible para revisión | `data-certify`/`gate` evalúa el expediente, no concede certificación |
| Certificado institucionalmente | Referencia vigente y decisión verificada; publicación por plataforma |
| Suspendido / retirado | Revocar consumo o aplicar fallback autorizado; remediar y revalidar |

Ejemplo: `merchant_daily_kpis` agrupa por comercio, día y moneda. Reconciliar intentos y aprobaciones con Silver, validar definiciones, duplicados y cierre contable, acordar SLO y controlar filas/columnas. Una evidencia externa de conciliación faltante impide declarar que Gold está certificado. La aprobación de publicación semántica es separada, para un propósito y versión concretos. Ver [política de arquitectura y acceso](access-matrix.md) y [operaciones](data-gov-skill-operations.md).
