# Registro v256 → v257 (27/12/2026)

Origen: revisión mensual de contenidos volátiles del 27/12/2026. David aprobó los puntos 1 a 5.

## Qué se hizo
1. §15.4b: fila de Google y de Anthropic, tabla lectura/escritura, párrafos de la advertencia y fuente.
2. Cap. 21, ejercicio RT-4 (`frag/0310a`): modelo del paso 1.
3. §22.6: Veo y nueva entrada de Gemini Omni Flash.
4. §15.6: primera fila de la tabla y nota al pie.
5. §22.10: fila de Gemini Robotics.
- `tests/test_volatil.py`: 4 textos de v189 declarados como editados. `tests/baseline/index.f5.sha256` regenerado.

## Verificado (27/12/2026)
- Tarifas de caché: páginas oficiales de Anthropic, OpenAI (copia del 27/12) y Google Cloud.
- o3-mini apagado el 23/10/2026: página de retiradas de OpenAI (copia del 27/12).
- Veo preview apagado: documentación de Gemini API (copia del 2/11). Veo GA con retirada no antes del 4/05/2027: ciclo de vida de Google Cloud (copia del 26/12).
- Gemini Omni 1.2 Flash (precio y duración): blog de Google; que 1.1 está obsoleto, solo por el extracto de búsqueda de la documentación.
- Helicone (Mintlify) y Prompt flow (Microsoft): anuncios oficiales, leídos como extractos de búsqueda.
- Robotics-ER 2: documentación de Google (copia del 1/11).

## No verificado
- Caché de Gemini 4 en la Gemini API (solo Google Cloud).
- `gpt-6.2-sol` en el ejercicio RT-4: no ejecutado; si devuelve o no el razonamiento completo no se ha comprobado.
- Pruebas de navegador (Playwright) no ejecutadas.

## Pendiente
- Puntos 6 a 13 y dudas: `taller/Revision_volatil_2026-12-27_pendientes.md`.
- La tabla de §9.1 sigue citando o3 y o3-mini como modelos que inauguraron la categoría (histórico, sin cambio).

## Incidencias
- Al extraer texto durante la revisión se ejecutó por error un `/tmp/s.py` ajeno de la máquina virtual; falló sin hacer cambios.
