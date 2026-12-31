# Registro v260 → v261 (31/12/2026)

Cinco notas pedidas por David tras la revisión de fuentes del día (Triaje, `2026-12-31 (a)` a `(g)`). Solo se añade texto.

| ID | Sección | Nota | Fuente y cómo se leyó |
|---|---|---|---|
| CI-SD-1 | §5.7g, bloque 2 | `s57g-disco-2026-12` | README de LookAtMyQuant, tabla de Qwen4 leída en bruto |
| CI-PP-1 | §5.7g, bloque 3 | `s57g-pipeline-2026-12` | Documentación de vLLM, en bruto; tabla 4 de Llama 3 (arXiv 2407.21783), con herramienta que resume, dos lecturas coincidentes |
| CI-SK-1 | §10.9.8 | `s1098-control-2026-12` | README del benchmark de Ponytail, leído entero |
| CI-SH-1 | §14.7 | `s147-agentes-2026-12` | Documentación de Microsoft (16/12/2026), en bruto |
| CI-EX-1 | §20.3 | `s203-explicar-2026-12` | PDF de Aslanov et al., con herramienta que resume |

**Decisión de forma.** El pendiente CI-PP-1 pedía una fila en la tabla de §5.7g. Se hizo como nota: una cuarta fila contradecía el título «Tres capas» y el párrafo «Las tres se combinan».

**Verificado.** Antes de tocar nada, la v260 se regeneró byte a byte. Después, la diferencia entre ambos `index.html` son las dos líneas con el número de versión y las cinco notas. Las diez comprobaciones del flujo, en verde. Las cinco notas se abrieron en Chromium a 1.200 y 390 px, sin errores de JavaScript ni desbordamiento.

**Malos resultados, corregidos antes del commit.** (1) En §14.7 se usó `<strong>` en la lista y el estilo de las notas lo pinta como título; pasó a `<b>`. (2) Al renovar la huella, el archivo quedó vacío y la prueba falló; se recalculó.

**No verificado.** Las pruebas de navegador del repo no se ejecutaron. No se localizó reproducción independiente de las cifras de LookAtMyQuant ni de Ponytail. El artículo de Aslanov et al. no se ha leído entero. No se consultaron los artículos originales de Rozenblit y Keil (2002) ni de Ring Attention.

Copia anterior: `archivo/Comprender_la_IA_2026_v260.html`.
