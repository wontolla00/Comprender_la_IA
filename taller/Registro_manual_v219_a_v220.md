# Registro manual v219 → v220 (16/12/2026)

Tanda 1 de la revisión del Cap. 5, aprobada por el autor ("aplica la tanda 1 como v220"). Informe de partida: `taller/Informe_revision_cap5.md`.

## Qué se cambió (fragmentos en `manual/src`)
| Fragmento | Cambio |
|---|---|
| `frag/0104_html_s52b` | Fila Mixtral: «GQA + MoE (atención densa)»; MLA: −93,3 % (≈15×) en dos filas |
| `frag/0117_html_s55c` | Mixtral fuera de la lista SWA; recuadro MLA: fórmula 2 × n_heads × d_head, ejemplo 2 × 32 × 128 = 8.192, «≈15×» |
| `frag/0119_html_cabecera`, `frag/0431_html_glosario-extendido` | MLA: −93,3 % (≈15×) |
| `frag/0120_html_s55d` | Qwen 2.5: YaRN en inferencia; nota sobre Qwen2.5-1M |
| `volatil/modelos/0125_html_s57c` | Outliers en las activaciones; «en en» |
| `frag/0116_html_cabecera` | LongBench v2 (Bai et al., 50,1 % / 57,7 %, 2024); T=0 «casi determinista»; dos botones del checkpoint reparados; barras invertidas |
| `frag/0123_html_s57` | LoRA (10.000×, Hu et al. 2021), QLoRA (65B / 48 GB); dos erratas |
| `frag/0112`, `0116`, `0023`, `0031` | Temperatura 0: «en principio», «alta consistencia (no perfecta: ver §4.3)» |
| `frag/0128_html_s57f` | «Cap. 5.1-5.7» → «§5.7»; punto y coma |

## Qué se verificó
Leído el 16/12/2026: `config.json` de Mixtral-8x7B-v0.1; ficha de Qwen2.5; LLM.int8() (texto: activaciones, «hasta 20×», ≤ 7 dimensiones, 100 % de capas desde 6,7B); abstracts de LongBench v2 (humanos 53,7 %, directo 50,1 %, o1-preview 57,7 %), DeepSeek-V2 (−93,3 % frente a DeepSeek 67B), QLoRA (65B/48 GB), LoRA (10.000×, 3× de memoria); AI Index 2026 cap. 2 (recoge 57,7 y 53,7, cita a Bai et al., sin nombrar el modelo).

## Una segunda opinión externa (Meta AI)
El autor pidió una contrastación a Meta. Coincide en 6 errores; aportó matices que se incorporaron (Qwen2.5-1M, el −93,3 % es del sistema V2 completo, LoRA 10.000×). Dos afirmaciones suyas no se adoptaron: «outliers 50–100×» (el paper dice hasta 20×) y que el AI Index sea solo «citar al mensajero» (sí recoge la cifra, citando a Bai et al.). Sus hipótesis sobre el origen de los errores no se verificaron.

## Malos resultados y rectificaciones
- En el informe inicial planteé el LongBench v2 como «mal atribuido al AI Index»; la comprobación posterior mostró que el AI Index sí recoge la cifra y cita a Bai et al. La corrección que queda es otra (no distinguir directa/razonamiento largo, sin fecha ni fuente primaria).
- Mi cifra propuesta para LoRA («≈ 0,1–1 %») no tenía respaldo; se usó la del abstract.
- Dos botones del checkpoint de §5.5b estaban rotos desde antes (comillas escapadas dentro de un atributo): las explicaciones de las opciones erróneas no se mostraban. Texto de la explicación reescrito por mí: **revisar por el autor**.
- `menciones_movidas` sigue fallando por una mención de §2.4b ya existente en v219 (fragmento `0095_html_s47b`, no tocado).
- `dist/web` se bloqueó por permisos de borrado en el entorno; se concedió el permiso de borrado en la carpeta del repositorio para esta sesión.

## Qué NO se verificó
Ejecución en navegador (los tests con Playwright no corren aquí): conviene abrir §5.5b y probar las tres opciones del checkpoint 2. Los datos de tanda 2 y 3 siguen pendientes.
