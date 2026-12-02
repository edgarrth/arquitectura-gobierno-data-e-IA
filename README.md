# Arquitectura de gobierno de datos e IA

Framework de referencia para gobierno empresarial de datos e inteligencia artificial. Una sola rama `main`, perfiles Traditional y Agile sobre el mismo conjunto de reglas. **Conocimiento v1.1.0, framework ejecutable v1.0.0 (candidato)**. Las definiciones internacionales se distinguen de las extensiones AX. El repositorio puede utilizarse sin instalar agent-skills.

## Base de conocimiento

[Índice completo](docs/index.md) · [Metodología](docs/framework.md) · [Implementación](docs/implementation.md) · [Ejemplo de pagos](docs/examples/payments.md).

Contiene estrategia, modelo operativo, roles, políticas, riesgos, controles, gobierno de datos, calidad, modelos, GenAI, agentes, seguridad, ModelOps, auditoría, indicadores, arquitecturas y perfiles de implementación. Se consolidaron los documentos duplicados de las ramas originales y los templates en registros realmente utilizables. `consolidation-map.json` indica la sección que conserva cada tema de origen; no se mantienen versiones metodológicas contradictorias.

## Fuentes de verdad y actualización

- `framework/framework.json`: reglas ejecutables, controles, flujos, roles y política de riesgo canónicos. Los cambios de reglas requieren versión del framework, revisión y coordinación con las skills; no se importan como conocimiento.
- `docs/`: base de conocimiento explicativa. Las tablas canónicas y navegación se generan desde el JSON. `knowledge-manifest.json` registra versión, hash del framework y hashes de todos los documentos.
- `agent-skills`: motores, configuraciones y estructura de skills propios. Puede actualizar su conocimiento desde este repo sin ejecutar scripts remotos ni sustituir políticas personalizadas. Importar una revisión compatible, validar y activar explícitamente. Las skills se ejecutan offline con la copia distribuida.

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
