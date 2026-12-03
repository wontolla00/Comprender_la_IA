# Registro v178 → v179 (§12.4b, estudio independiente)

## Qué cambió
- `index.html`: párrafo nuevo al final de §12.4b, antes de §12.4c.

## Verificado
- Resumen de arXiv 2611.15592 (Rastogi, 12/11/2026; v4 del 20/11/2026): cinco cabezas de lectura con mismo modelo base, 15 fuentes públicas de entrenamiento y misma receta; 81,3-82,0 % en dominio con Qwen3-0.6B; cabeza de 0,5 M de parámetros igual que una de 27 M con la mitad de tiempo de inferencia; responder todas las preguntas en un prompt iguala la precisión con inferencia 1,6 veces más rápida; el tamaño del modelo base pesa más (Qwen3-4B: +4 puntos en dominio, +11 en fuentes retenidas). El resumen menciona Jev solo como contexto y dice que su arquitectura y datos no están publicados.
- Estructura de la página: div y tablas equilibrados, sin ids duplicados.

## Sin verificar
- Solo se leyó el resumen: no se conoce el diseño experimental completo ni si hay resultados de calibración en el cuerpo del artículo.
- Aspecto visual del párrafo en pantalla: no se comprobó en navegador.

## Contraste del post de origen (no se traslada)
- Aritmética del cuadro de coste correcta (0,42; 90; 300; 9,42 $), pero depende del 10 % que escala (con el 30 % del repositorio citado, unos 27,4 $); precios de Kimi K3 correctos (3/15 $ por millón, 1.048.576 tokens, sin tramos); 193,6×/444,6× sin baselines ni metodología en la web de TypeSafe (su vídeo da unas 171× y 75×); la ejecución de Hassan del post (96/100) no figura en su repositorio (que documenta 92/100, 30 a Kimi, unos 0,102 $).

## Adenda 02/12/2026 (tarde)
- Tabla de casos de uso de Jev contrastada con fuentes de terceros: confirmadas Browser Use (~7 s, 0,0039 $), 1kpapers (1.018 artículos, ~0,08 $, 256 ms) y compactación ~1M a 86K tokens (una sesión, cifra publicada). Sin encontrar: Riley Brown, awlevin, jev-trader, ruta Zúrich–Londres, 3,99 $ del LLM, LangChain y Pydantic AI. Detalle en el Triaje `2026-12-02 (h)`.
- 03/12/2026: el autor tampoco localizó en ninguna fuente las cifras no encontradas de la tabla; constan como no localizadas por ninguno de los dos.
