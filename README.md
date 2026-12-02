# Arquitectura de gobierno de datos e IA

Framework de referencia para gobierno empresarial de datos e inteligencia artificial. Una sola rama `main`, perfiles Traditional y Agile sobre el mismo conjunto de reglas. **Conocimiento v1.3.0, framework ejecutable v1.0.1 (candidato)**. Las definiciones internacionales se distinguen de las extensiones AX. El repositorio puede utilizarse sin instalar agent-skills.

## Base de conocimiento

[Índice completo](docs/index.md) · [Metodología](docs/framework.md) · [Implementación](docs/implementation.md) · [Perfiles Traditional y Agile](docs/13-perfiles/index.md) · [Ejemplo de pagos](docs/examples/payments.md).

Contiene estrategia, modelo operativo, roles, políticas, riesgos, controles, gobierno de datos, calidad, modelos, GenAI, agentes, seguridad, ModelOps, auditoría, indicadores, arquitecturas y perfiles de implementación. Se consolidaron los documentos duplicados de las ramas originales y los templates en registros realmente utilizables. `consolidation-map.json` indica la sección que conserva cada tema de origen; no se mantienen versiones metodológicas contradictorias.

## Fuentes de verdad y actualización

- `framework/framework.json`: reglas ejecutables, controles, flujos, roles y política de riesgo canónicos. Los cambios de reglas requieren versión del framework, revisión y coordinación con las skills; no se importan como conocimiento.
- `framework/profiles/{traditional,agile}.json`: guías operativas AX, versionadas con el conocimiento; referencian las reglas comunes, sin redefinir el motor. `build_knowledge.py` genera sus páginas y valida roles, etapas y referencias.
- `docs/`: base de conocimiento explicativa. Las tablas canónicas y navegación se generan desde el JSON. `knowledge-manifest.json` registra versión, hash del framework y hashes de todos los documentos.
- [agent-skills](https://github.com/edgarrth/agent-skills) (URL del proyecto; acceso remoto no verificado): motores, configuraciones y estructura de skills propios. Puede actualizar su conocimiento desde este repo sin ejecutar scripts remotos ni sustituir políticas personalizadas. Importar una revisión compatible, validar y activar explícitamente. Las skills se ejecutan offline con la copia distribuida.

## Comprobación y publicación

```bash
python scripts/build_knowledge.py --check
python -m unittest discover -s tests -v
python scripts/governance.py plan --input examples/payments/case.json
# Para editar docs: actualizar VERSION en build_knowledge.py, regenerar y revisar
python scripts/build_knowledge.py
# Exportar únicamente conocimiento (opcional)
python scripts/build_knowledge.py --check --out governance-knowledge.zip
```

Para navegar como sitio: `pip install -r requirements.txt` y `mkdocs serve` o `mkdocs build --strict`. En GitHub Pages, configurar GitHub Actions como fuente de publicación. El pipeline verifica documentos generados y manifiesto antes de construir. Los controles son candidatos; ninguna salida certifica cumplimiento ni concede acceso. Revisar material licenciado y obligaciones legales aplicables.

## Coordinación con agent-skills

Los nueve consumidores son `ax-data-gov`, `ax-arch-kit`, `ax-create-proj`, `ax-audit-code`, `ax-security-kit`, `ax-assessment`, `ax-domain-kit`, `ax-tech-strategy` y `ax-team-kit`. Tras revisar y regenerar el conocimiento de este repositorio, desde la raíz del monorepo ejecutar `python tools/sync_governance_knowledge.py --source ../arquitectura-gobierno-data-e-IA` para ver diferencias y añadir `--apply` para actualizar la copia distribuida. Incrementar versiones de las skills afectadas, probar y publicar los repositorios coordinadamente. La distribución no incorpora los JSON de perfiles como reglas ejecutables: sus páginas generadas son el conocimiento que se consulta. Si cambian reglas canónicas, coordinar primero la versión del pack ejecutable y sus consumidores. Los cambios internos del monorepo que no afecten el conocimiento no requieren modificar este repositorio.

## Gobierno de datos integral (1.3.0)

La [guía de implementación de datos](docs/04-data-governance/data-governance-strategy.md) cubre estrategia, onboarding, dominios/CDE, metadatos/glosario/catálogo, calidad y remediación, contratos/productos, certificación, MDM/RDM, linaje, privacidad, retención, KPIs y ciclo de vida Traditional/Agile. [Mapa de operaciones](docs/04-data-governance/data-gov-skill-operations.md) identifica qué automatiza `ax-data-gov` y qué corresponde a plataforma o autoridad humana. El repo es la fuente única de método; la skill mantiene CLI, IO, implementaciones y una copia local de este conocimiento. La revisión 1.0.1 del framework solo modifica versión y URL de procedencia por el renombrado; conserva controles, políticas y motor. No importar reglas a través de la actualización de Markdown.
