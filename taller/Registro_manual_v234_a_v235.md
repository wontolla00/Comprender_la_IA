# Registro v234 → v235 · Cap. 8, B4 · 2026-12-17

- David no confirmó que HyperRAG esté en producción en Empreinte; §5.7d lo describe como laboratorio con un solo usuario. Se retira la afirmación de §8.8.
- Similitudes coseno: origen en `Registro_manual_v76_a_v77.md` (0.928 / 0.966 / 0.992, `all-MiniLM-L6-v2`). Intento de recalcular aquí: sin torch ni sentence-transformers, y huggingface.co bloqueado por el proxy de la sesión. Pendiente: ejecutar `taller/reproducir_similitudes_cache_semantica.py` en el entorno de HyperRAG y anotar versiones.
- Fragmentos 0207 (§8.8) y 0336 (§15.4b).

## Reproducción de las similitudes (2026-12-17, 20:34, equipo de David)

Ejecutado `taller/reproducir_similitudes_cache_semantica.py` en el entorno de HyperRAG (Windows, Python 3.13, sentence-transformers 3.4.1; versión de torch no registrada; aviso «triton not found», sin efecto en el resultado):

| Par | Similitud medida | Publicada en §8.8 |
|---|---|---|
| "Is the API rate limited?" / "Is the API not rate limited?" | 0.928 | 0.928 |
| "hay límite de peticiones" / "no hay límite de peticiones" | 0.966 | 0.966 |
| "How do I reset my password?" / "How can I reset my password?" | 0.992 | 0.992 |

Coinciden las tres con las cifras del manual: no hay cambios en §8.8. El pendiente de la sección anterior queda cerrado.
