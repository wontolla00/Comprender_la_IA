# Registro v239 → v240 (17/12/2026) — Cap. 8, B8

## Cambios (§8.8, fragmento 0207)
1. Caching: «entre un 50% y un 90%» → descuentos de lectura fechados (dic. 2026), coste de escritura (Anthropic 1,25× / 2×) y enlace a §15.4b.
2. Compresión + modelos de razonamiento: eliminada la afirmación sin fuente («más sensibles a la pérdida de contexto», «degradar significativamente»). Sustituida por «no hay medición; mide antes y después».

## Fuentes (consultadas 17/12/2026)
- Anthropic, precios y prompt caching: escritura 5 min 1,25×, 1 h 2×, lectura 0,1× (0,025× en Fable 5.1/Mythos 5.1; 0,05× en Opus 5.5).
- OpenAI Cookbook «Prompt Caching 201»: 50 % (gpt-4o), 75 % (gpt-4.1), 90 % (gpt-5-nano, gpt-5.2).
- arXiv:2603.23527 (compresión de prompts, 5.400 llamadas): solo se leyó el resumen; no trata modelos de razonamiento.

## Resultado negativo
No se encontró ninguna fuente que respalde que los modelos de razonamiento sean más sensibles a la compresión. La afirmación original era criterio no medido.

## Pendiente para Cap. 15
§15.4b dice que Anthropic y OpenAI cobran la escritura por encima del precio de entrada; la guía de OpenAI indica caching automático sin cargo adicional por escritura. Revisar y fechar la tabla.

## Pendiente de B8
Última frase de «Otras arquitecturas» (§8.5) sobre `dspy.ReAct` / `dspy.ProgramOfThought` (a petición de David).
