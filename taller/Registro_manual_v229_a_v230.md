# Registro v229 → v230 (17/12/2026)

Aplicados A1–A9 y A12 de `Informe_revision_cap8.md`. Detalle en el CHANGELOG.

## Error mío en el informe
- A10 («estatus: criterio de diseño» como resto de etiqueta) era un falso positivo: en el HTML es una insignia (`<span>`) dentro del título de las secciones «Concepto del autor»; al quitar las etiquetas para leer, aparecía pegada al título. No se toca.

## Decisiones
- A2: se eligió reescribir el ejemplo con `json_schema` + `strict` en lugar de renombrar el apartado.
- A4: la etiqueta «Ejecutable» se sustituyó por «Sin ejecutar en esta edición», como en 7.5 (v228). Se podría ejecutar DSPy con un modelo local por Ollama (pendiente).
- A5: `RAGModule` se importa desde `rag_module.py` (la clase de §8.5) en lugar de duplicarla, para que `load()` encuentre la misma estructura.
- A9: en la sección ★ de 8.8b solo se cambió la remisión («más latencia acumulada, menor fiabilidad conjunta (§10.3)»); el texto del autor no se tocó.
- test `menciones_movidas`: la primera versión de la remisión a §6.10 la dejó sin enlazar (la sección vive en `volatil/`); corregido con enlace (`#s610`). Queda 1 mención preexistente (§2.4b).

## Verificado
- GBNF = GGML BNF (documentación de llama.cpp); JSON mode frente a Structured Outputs (documentación de OpenAI); `dspy.LM`, `dspy.configure` y `Evaluate` → `EvaluationResult.score` (documentación de DSPy); LLMLingua (artículo y Microsoft Research); cierre de Humanloop (comunicado de la empresa).
- Que §10.3 no trata latencia y que no existe ningún `.ipynb`: por búsqueda en el repositorio.

## No verificado
- Código de DSPy y de LLMLingua: no se ha ejecutado. Argumentos de `compress_prompt` y claves del resultado: marcados «comprueba en tu versión».
- La lista completa del informe (B1–B13, C1–C3) y las cifras de Chakrabarti (A11).

## Tests
Verdes: test_volatil (7 textos de v189 declarados en EDITADOS), test_reensamblado (línea base regenerada), test_remisiones 33/0, test_completo 1085 ids/0 problemas, menciones_movidas 1 (preexistente).
