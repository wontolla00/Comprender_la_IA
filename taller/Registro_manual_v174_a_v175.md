# Registro v174 → v175 (figura-síntesis del Cap. 0)

## Qué cambió
- Figura del pipeline de inferencia: de 9 a 11 pasos (posición; softmax separada de los logits); barras PREFILL/DECODE y bucle reajustados; nota al pie ampliada (RoPE, temperatura antes de la softmax).

## Verificado
- Prefill y decode contra DistServe (arXiv 2401.09670) y Sarathi (arXiv 2308.16369): prefill procesa todos los tokens del prompt en paralelo; el decode procesa un token por paso con la caché KV.
- Sintaxis del SVG y estructura de la página (ver comprobaciones del commit).

## Sin verificar
- Que RoPE actúa sobre Q y K y no sobre el embedding es lo que ya recoge §5.5d; no se releyó el artículo de RoPE ahora (no se pudo abrir).
- Aspecto visual de la figura en pantalla: no se comprobó en navegador.
