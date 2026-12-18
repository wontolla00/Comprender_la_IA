# Registro v240 → v241 (18/12/2026) — Cap. 8, B8 (cierre)

## Cambio (§8.5, fragmento 0203, «Otras arquitecturas»)
La frase final citaba `dspy.ReAct` y `dspy.ProgramOfThought`. Verificado:
- `dspy.ReAct`: existe en dspy.ai/current (firma `ReAct(signature, tools, max_iters=20)`). Notas de 3.5.0 (agregador newreleases.io, secundario): ReActV2 pasa a llamarse `dspy.ReAct`; el nombre antiguo queda obsoleto hasta 3.6.
- `dspy.ProgramOfThought`: la página de la API redirige a `dspy.RLM`, cuya documentación (copia del 10/12/2026) dice que ProgramOfThought y CodeAct quedaron obsoletos en 3.4 y se eliminaron en 3.5; RLM es «un reemplazo, no un alias de compatibilidad».

## Error del manual detectado
El manual citaba un módulo que ya no existe en la versión actual de DSPy (un lector con 3.5 obtendría un error).

## Límites
- La eliminación se apoya en la página de RLM (resumida por WebFetch) y en notas de versión de un agregador; no se abrió el repositorio de GitHub.
- No se ejecutó código DSPy.

## Incidencia técnica
`dist.py` falló con PermissionError (borrado de dist/); se volvió a pedir permiso de borrado al repositorio.
