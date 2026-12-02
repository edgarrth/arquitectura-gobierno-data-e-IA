# Política de uso y protección de datos

La política de datos es empresarial: se aplica a BI, integraciones, analítica, modelos y agentes. Se fundamenta en DAMA, ISO/IEC 38505-1 y referencias CDMC para cloud. La clasificación y los controles operativos son AX y requieren aprobación corporativa.

| Clasificación ilustrativa | Ejemplo | Tratamiento a evaluar |
|---|---|---|
| Público | Catálogo público | Integridad, licencia y vigencia |
| Interno | Definiciones y procedimientos internos | Acceso por rol y finalidad |
| Confidencial | Monto, score o comportamiento | Cifrado, minimización y acceso restringido |
| Restringido | Secretos, datos especialmente sensibles | Segregación, tokenización o bloqueo según política |

No almacenar secretos ni CVV en prompts, logs ni activos semánticos. Para PAN, datos personales, financieros y transferencias aplicar restricciones legales y contractuales verificadas, no confiar en hashing como anonimización. Datos sintéticos no eximen de revisar similitud o riesgo de reidentificación. Definir retención con el responsable y verificar eliminación/archivo en plataforma.

Fuentes para IA: Silver y Gold autorizados vía AI Semantic; repositorios documentales gobernados según autorización. Entrenamiento experimental en Exploratory con finalidad y TTL. Ver [arquitectura de datos](../12-reference-architecture/ai-data-architecture.md) y [privacidad](pii-protection-standard.md).

## Flujo de acceso y protección aplicable a todos los usos

Solicitar identidad/rol, activo/columnas, finalidad, duración, entorno y consumidores; owner confirma finalidad y clasificación; seguridad/custodio verifica política, mínimo privilegio, segregación, filtros y vigencia. Plataforma concede por canal autorizado y aporta evidencia efectiva (por ejemplo test positivo/negativo de permisos sin datos reales). Registrar la decisión referenciada; revocar al vencer o cambiar finalidad, responsable o versión. `access` comprueba declaración, `data-authorization` vincula decisión humana a hash; ninguna concede permisos. Para transferencias, soberanía y cloud, documentar jurisdicción, destinatarios, localización, evaluación contractual/legal y tratamiento antes de compartir. Ver [retención](data-retention-lifecycle.md).

---

**Vigencia y alcance.** Guía de implementación del framework AX 1.0.1 (candidato). Las obligaciones, IDs, umbrales y reglas de aplicabilidad se consultan en [el catálogo canónico](../03-risk/ai-controls-catalog.md) y en `framework/framework.json`. Los ejemplos y recomendaciones de diseño no constituyen requisitos oficiales ni aprobaciones.
