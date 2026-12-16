# Registro manual v220 → v221 (16/12/2026)

Tanda 2 de la revisión del Cap. 5, aprobada por el autor ("tanda 2"). Partida: `taller/Informe_revision_cap5.md` (partes B y D).

## Resultados de la comprobación (antes de editar)
| Punto | Resultado |
|---|---|
| Llama 3 «128K» | Falso: 8K en la ficha de Llama 3; 128K llega con Llama 3.1 (blog de Meta) |
| GPT-2 «2K» | Falso: `n_positions` = 1024 |
| Mistral 7B «capas alternas» | No lo dice el artículo: ventana W = 4096 (se infiere que en todas las capas; el texto no lo afirma), contexto 8192, 8 cabezas KV |
| Destilación R1 | SFT de 2–3 épocas sobre ≈ 800k muestras (600k de razonamiento por rejection sampling + 200k sin razonamiento) |
| Phi-3 Mini | 3,8B, 3,3T tokens, datos web filtrados y sintéticos; el abstract no nombra teacher ni GPT-4 |
| TRL | La documentación de SFTTrainer describe `completion_only_loss` y `assistant_only_loss`; no menciona `DataCollatorForCompletionOnlyLM` (no dice que esté eliminado) |
| Groq–Nvidia | Licencia no exclusiva, equipo directivo a Nvidia, Groq independiente con GroqCloud (IEEE ComSoc, 26/12/2025); sin precio en el comunicado |
| DeepSeek-V4 | Cifras 27 % / 10 % correctas para V4-Pro frente a V3.2; envío 26/04/2026 con ID 2606.19348 (incoherente) |

## Cambios
Fragmentos `0103`, `0104`, `0113`, `0117`, `0119`, `0120`, `0123`, `0128`, `0431` y `volatil/modelos/0125`–`0127`. Detalle en la entrada v221 del CHANGELOG.

## Malos resultados y decisiones del editor (revisar)
- Reescribí frases del autor: la de §5.7.7 («el doble de veces… 3 sesiones») pasa a una expectativa sin cifra; la de §5.7f.1 gana una salvedad. Si prefieres otra redacción, dímelo.
- «Cabezas especializadas» y «corriente intent-first»: suavizados sin fuente nueva (no había ninguna que citar).
- La nota de Groq lleva mi juicio («la hoja de ruta de la LPU… es ahora una incógnita»): es una inferencia mía; quítala si la consideras excesiva.
- Qwen2 y GPT-3 se comprobaron después, a petición del autor: GPT-3 nctx = 2048 (Brown et al., 2020, §2.1); Qwen2-7B-Instruct 32.768 de serie y 131.072 con YaRN. Solo se leyó la ficha de la variante 7B-Instruct de Qwen2.
- `menciones_movidas` sigue fallando (mención de §2.4b en `0095_html_s47b`, preexistente).
- El resto de la tanda 2 que NO se tocó: Mistral queda en 8K; no se tocó la fila de Gemma 2 ni las de T5/BERT; DeepSeek-V4 «abril 2026» queda hasta aclarar la fecha.
