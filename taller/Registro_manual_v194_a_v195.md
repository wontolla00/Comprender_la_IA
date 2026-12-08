# Registro v194 → v195 (08/12/2026)

**Qué se hizo.** Siete propuestas del informe del Cap. 0, con la opción A para las cifras de tokenización. Detalle en el CHANGELOG.

**Verificado.** Nueve pruebas y `test_completo` en verde; `test_volatil` necesitó declarar como editados 19 textos del Cap. 0 (comentario en el propio test); línea base de `test_reensamblado` regenerada. Navegador: sin errores de página; el bloque opcional de §0.4.6.6 se oculta en núcleo y `#s0466` lo reabre.

**Fallos y malos resultados.** `test_volatil` falló al principio, como era de esperar, por los textos editados; me pareció raro un fallo sobre el aviso «Simulación ilustrativa» del laboratorio y era porque contiene «(ver 2.2)», que corregí. En v194 olvidé el índice general; ya corregido allí. En esta versión también añadí «avanzado · opcional» a la entrada de §0.4.6.6 del índice.

**Texto nuevo para aprobar.** Recuadro fundido de tokenización (sin cifras), rótulo «Sección 0.4 (continuación) · La abducción y las siete pruebas públicas de alucinación — Avanzado · Opcional», avisos de adelanto de §0.2.4 y §0.2.6, «avanzado · opcional» en el índice.

**No verificado / pendiente.** La nota «deriva de identidad» de §0.4.3 sigue sin marcar como opcional. Otras páginas del manual pueden repetir «30–50 %» o «×1,3/×1,6» fuera del Cap. 0 (busqué «30–50 % más tokens» y «1,6 (español)» en todos los fragmentos y no hay más). El vocabulario pequeño → peor terminología técnica (caso 4 del recuadro) conserva su formulación original sin fuente.

# Texto retirado en v195 (verbatim, para el registro)

## Objetivo duplicado (cabecera Cap. 0)

```html
<li style="font-size:.9rem;color:var(--text);display:flex;gap:.6rem;"><span style="color:var(--green,#16a34a);font-weight:700;flex-shrink:0">Explicar</span><span>por qué un LLM predice en lugar de "saber" — y qué implica eso para la fiabilidad de sus respuestas.</span></li>
```

## Nota de Corrección Técnica (laboratorio de tokenización)

```html
<div class="tech-note">
<h3>💡 Nota de Corrección Técnica (Sección 0.2.2 / 0.2.3)</h3>
<p><strong>Fe de erratas integrada:</strong> Históricamente, ciertas versiones del manual atribuían la robustez ante caracteres desconocidos de forma nativa a <em>SentencePiece</em>. <strong>Aclaración:</strong> Esta propiedad no es un rasgo de la envoltura de SentencePiece, sino una consecuencia mecánica directa del diseño de <strong>BPE a nivel de byte (Byte-Level BPE)</strong> utilizado por tokenizadores modernos como <code>tiktoken</code> (GPT-4) o Llama 3.</p>
<p>Al mapear el texto directamente a secuencias de bytes <strong>UTF-8</strong> [0-255] en lugar de caracteres completos:</p>
<ul>
<li>Se garantiza un vocabulario compacto inicial y <strong>cero tokens desconocidos (&lt;unk&gt;)</strong> (todo es representable, aunque no necesariamente de forma eficiente).</li>
<li>Contribuye al <strong>sobrecoste multilingüe</strong> (el español suele consumir más tokens que el inglés; la cifra depende del tokenizador, y el manual no fija un porcentaje): los caracteres como "ñ", "á", "¡" o "¿" ocupan 2 bytes en UTF-8, pero el factor principal es que el vocabulario está sesgado hacia el inglés.</li>
</ul>
</div>
```

## «Por qué la tabla ya no lleva porcentajes» (§0.4.2)

```html
<div class="warn yellow" style="margin-top:10px">
<strong>Por qué la tabla ya no lleva porcentajes:</strong> hasta esta edición, la columna mostraba rangos ("Alta 60-80%", "Media 30-50%") sin fuente — la misma inconsistencia que motivó la retractación explícita de la cifra "60-90%" del diagrama anterior, pero que entonces no se corrigió aquí. Los rangos siguen visibles al pulsar cada fila, donde van acompañados del aviso "orientativo, sin fuente validada"; en la tabla se han retirado porque un lector que solo mira la tabla nunca llegaba a ver ese aviso. Las etiquetas (Alta/Media/Muy alta) son orden relativo declarado por el autor, no métrica empírica validada.
</div>
```

## Dos recuadros de tokenización retirados de §0.2.7 (con cifras sin fuente)

```html
<div class="warning">
<strong>🔧 Esto rompe en producción cuando…</strong>
  La tokenización afecta directamente al coste y al comportamiento. Tres casos concretos: (1) los idiomas con morfología rica (español, árabe, turco) consumen más tokens por palabra que el inglés — un sistema calibrado en inglés puede triplicar su coste al migrar a español; (2) los números, fechas y códigos se tokenizan de forma imprevisible — "2024-03-15" puede dividirse en 4–6 tokens según el tokenizador, lo que afecta a tareas de extracción de datos estructurados; (3) los modelos con vocabulario pequeño tienen peor rendimiento en terminología técnica de dominio específico. Antes de elegir modelo, prueba siempre tu corpus representativo en el tokenizador del modelo objetivo.
</div>
<div class="warning" style="border-color:#7c3aed;background:var(--purple-light);">
<strong style="color:#7c3aed;">🔧 Esto afecta directamente a tus decisiones de ingeniería (tokens)</strong>
  La tokenización tiene tres consecuencias prácticas que debes conocer antes de diseñar un sistema: (1) <strong>Idiomas no occidentales consumen más tokens por palabra</strong> — un contrato en español o árabe puede costar 30–50% más tokens que el mismo documento en inglés; calibra tus presupuestos de contexto en consecuencia. (2) <strong>Los números y fechas se tokenizan de forma impredecible</strong> — "2024-01-15" puede ser 3 o 6 tokens según el modelo, lo que afecta a cómo el modelo "ve" los datos estructurados. (3) <strong>El límite de contexto es en tokens, no en palabras</strong> — cuando calcules si un documento "cabe" en el contexto, multiplica el número de palabras por 1.3 (inglés) o 1.6 (español) para estimar tokens.
</div>
```
