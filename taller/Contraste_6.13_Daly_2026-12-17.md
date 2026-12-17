# Contraste de §6.13 con Daly (17/12/2026)

Fuente: Daly, J. (4/06/2026). «From RAG to Memory Systems: Building Stateful AI Architecture». Oracle Developers Blog (PDF de 33 páginas leído entero; las figuras no se han revisado, solo el texto).

## Lo que coincide
- 6.13.1: los tres límites de meter más contexto (coste, calidad, el transcript es el formato equivocado) son los tres de Daly.
- 6.13.2 y widget `28-mem5.js`: los cinco tipos, la recuperación de cada uno (exacta para política y preferencia; híbrida con reranking para hechos; híbrida sobre el resumen para episodios; replay por `run_id` para traza) y los riesgos propios (deriva silenciosa de la política, memoria envenenada, precedente que se vuelve política, sin replay) coinciden con su tabla.
- 6.13.3: el bucle de cinco pasos y el prompt reconstruido en cada turno.
- 6.13.4: preferencias ≥0,5 con clave no vacía; hechos ≥0,7 con `run_id`; episodios al cerrar la tarea; políticas nunca auto-promovidas; contradicción → `superseded_by`; antipatrón de `status` aceptado del llamador.
- 6.13.6: en Daly `provisional` es transitorio (hechos y políticas con ámbito de tenant entran provisionales y no se recuperan por búsqueda semántica hasta pasar a activos). Es la premisa de tu inversión.

## Lo que no coincide o va más allá de Daly
| # | Dónde | El manual dice | Daly dice | Propuesta |
|---|---|---|---|---|
| D1 | 6.13.3 (recuadro) | «el transcript entra comprimido en memoria episódica» | El transcript se queda en memoria de traza (para replay); de él se destilan episodios y hechos | «queda en la memoria de traza y se destila en hechos y episodios» |
| D2 | 6.13.3 | «una conversación de 200 turnos produce el mismo tamaño de prompt que una de 10» | El prompt queda acotado por un presupuesto de tokens; lo que crece es el registro, no el prompt | «un tamaño acotado, que no crece con la longitud» |
| D3 | 6.13.4 (★) | «requiere confirmación explícita o repetición en al menos 2 turnos independientes» | «confirmación explícita o repetición a lo largo de varios turnos» (sin cifra) | Quitar «al menos 2» o marcarlo como criterio del autor |
| D4 | 6.13.4 (★) | Umbrales 0,5 y 0,7 como reglas | Valores de partida «razonables»; «ajústalos con tus datos; la primera versión será errónea» | Añadir «valores de partida de Daly; ajusta con tus datos» |
| D5 | 6.13.4 (★) | No aparece | El estado se calcula por ámbito y tipo: política y hechos de tenant entran `provisional`; preferencias, episodios y memoria de agente entran `active` | Una línea: es lo que da sentido al antipatrón del `status` y a la inversión de 6.13.6 |
| D6 | 6.13.4 (★) | No aparece | Deduplicación por hash del contenido + ámbito; ámbito como predicado duro antes del ranking | Una línea (el widget ya menciona el filtrado por ámbito para hechos) |
| D7 | 6.13.6 (★) | «en el modelo de Daly, la traza captura eventos estructurados y el texto es documentación» | La traza es un registro append-only de eventos (con `payload`); no dice que el texto sea «documentación» | «la traza es un registro de eventos para replay» |
| D8 | 6.13.4 (★) | Toda la sección lleva la etiqueta «Concepto del autor» | La puerta, sus reglas por tipo y el antipatrón del `status` son de Daly | Decidir qué es del autor (ver pregunta abajo) |

## Sin fuente en Daly (no es un defecto)
- «Dos filosofías de puerta»: selección semántica vía LLM (Claude Code, cuatro tipos y `MEMORY.md`) y gating determinista por reglas nombradas. No vienen de Daly; no verificadas aquí.
- Doble vía de promoción, los tres cambios de schema, `silence_rate`, el gemelo procedimental: aportación del autor, correctamente marcada ★ en 6.13.6.
- 6.13.7 (recibo de versión): atribuido a LangChain/OpenWiki; no verificado aquí.

## Otros detalles de Daly útiles al capítulo (opcionales)
- Fusión léxico 0,6 / vector 0,4, descarte por debajo de 0,4, niveles 0,7 / 0,5: presentados por Daly como experiencia propia en producción. Si se citan, con esa etiqueta.
- Antipatrón «promover con el pulgar arriba del usuario» y «memoria que nunca olvida» (TTL y decaimiento).
