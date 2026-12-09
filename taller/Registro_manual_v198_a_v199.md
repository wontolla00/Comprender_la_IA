# Registro v198 → v199 (09/12/2026)

**Qué se hizo.** Aprobada por el autor (09/12/2026) la redacción propuesta tras los tests de chunking y de recuperación (ver `Registro_evaluacion_recuperacion_chunking.md`). Se tocan `0479_html_s15-ejercicio-rag.html` y `0176_html_s6x.html`.

**Texto nuevo (sujeto a aprobación del autor).**
1. §1.5, comentario del código (3 líneas): «no hay un tamaño de chunk óptimo universal; mídelo con tus propios datos» · «comprueba el límite de tokens de tu modelo (max_seq_length): lo que queda más allá no entra en el vector» · «usa un solape de al menos el 10 %: sin solape se pierden hechos cortados por la mitad».
2. §1.5, párrafo bajo los avisos: pruebas de troceo del 09/12/2026 (hechos enteros 85–91 % sin solape frente a 96–98 % con 10–20 %; sin ganador entre 60 y 150 palabras; límites de 256 / 128 / 512 tokens; `all-MiniLM-L6-v2` trunca ≈ la mitad de los trozos o más con 150 palabras en español).
3. §6.x, nota tras el código con remisión a §1.5.

**Texto retirado (literal).** `# En producción: divide documentos largos en chunks de 256-512 tokens con un overlap del 10-15%`

**Cifras y su origen.** Tabla del test de chunking 2 (`resultados_chunking_2.txt`): intactos 85–91 % sin solape y 96–98 % con 10, 15 y 20 % (e5 y MiniLM, ES/FR/EN, n=202). Truncado de MiniLM con 150 palabras: 74–78 % en ES/FR en modo común (test de chunking 2) y 44–50 % en el test de recuperación 2 (distinto subconjunto de documentos/fuente); el texto dice «aproximadamente la mitad o más» para cubrir ambos.

**No verificado / límites.** Datos sintéticos, una ejecución, banco de normas internas; no se probaron PDF, tablas ni corpus reales; el efecto del solape 10 / 15 / 20 % no se distingue (IC ±6–7). §8.5 y §8.9 siguen sin aviso y sin leer. La nota de §6.x remite a §1.5 sin repetir cifras.

**Fallos.** El primer script de comprobación de compilación falló en §6.x por no quitar la etiqueta «✓ Ejecutable» (falso negativo, repetido bien). El texto de §1.5 previsto («cabe en el límite, ≈100 palabras en español») se retiró antes de escribirlo porque la parte 2 del test de recuperación no mostró ganancia por acortar.

**Pendiente.** Revisar §8.5 y §8.9 (si usan textos en español). Revisión de las 14 preguntas C2 marcadas en A y 2 en B.
