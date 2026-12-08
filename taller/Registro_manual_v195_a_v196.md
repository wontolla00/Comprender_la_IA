# Registro v195 → v196 (08/12/2026)

**Qué se hizo.** Propuestas del informe del Cap. 1 aprobadas por el autor (10A y 12A). Detalle en el CHANGELOG.

**Verificado.** Nueve pruebas y `test_completo` en verde; `test_volatil` con los textos editados declarados; línea base regenerada. Navegador: orden `s11 → s14 → s15 → s-puente-lora → s17 → s18raft`, ocultación en núcleo, `#s18raft-radio` reabre §1.8, sin errores de página.

**Fallos y malos resultados.** (1) Mi primer script falló antes de escribir nada por una expresión regular mal escapada (no dejó cambios a medias). (2) `menciones_movidas` detectó que «§2.4b» vive en una página volátil y debe ir enlazado; lo enlacé. (3) La etiqueta del ejercicio quedaba cortada en pantalla por larga; la acorté y pasé el detalle a un párrafo. (4) El fragmento 0059 contenía, además del ejercicio, el pie de navegación y el inicio de la cabecera del Cap. 2: hubo que partirlo para no dejar «Siguiente → Cap. 2» en medio del capítulo. (5) El enlace «1.x — Ejercicio práctico» de §1.6b apuntaba a §1.8, no al ejercicio: error previo.

**Texto nuevo para aprobar.** Objetivos «Elegir» y «Decidir»; recuadro «Caso ancla» en §1.4; frase del Resultado sobre el caso ancla y sobre las secciones opcionales; recuadro «La proporción de ejemplos con oráculo no es universal»; etiquetas «estimación del autor sin medición, dic. 2026»; etiqueta y párrafo de ejercicio no verificado; entrada «1.5» del índice.

**No verificado / pendiente.** El ejercicio de código sigue sin ejecutarse (necesita clave de API). La afirmación de §1.8 «si entrenas solo con oráculos el modelo aprende a confiar en todos los fragmentos…» se conserva y no está contrastada con el paper; el título del ejercicio sigue diciendo «ejecutable». El paper se consultó mediante la herramienta de lectura (copia del 21/11/2026), no en el PDF completo por mí.

# Texto retirado o sustituido en v196 (verbatim)

## Nota de proceso (§1.3, pipeline interactivo)

```html
Reemplaza el diagrama estático. Clic en nodo
```

## Nota de numeración (§1.6b)

```html
<p style="color:var(--muted);font-size:.82rem;margin:-8px 0 16px;font-style:italic;">(Nota de numeración: esta sección puente se referencia como "1.6b" por su posición justo antes de 1.7 — el capítulo no contempla secciones 1.5 ni 1.6 independientes.)</p>
```

## Frase de §1.6b sobre «Obligatorio»

```html
1.6b y 1.8 están marcadas "Obligatorio" porque cierran el arco del Cap. 1, no porque haga falta dominarlas hoy.
```

## Enlace «1.x» de §1.6b (apuntaba a §1.8)

```html
<a href="#s18raft" style="color:#0891b2;">1.x — Ejercicio práctico</a>
```

## Recuadro «El ratio distractor-oráculo importa» (§1.8)

```html
<div class="callout">
<strong>💡 El ratio distractor-oráculo importa</strong>
    El paper original de Zhang et al. encontró que el mejor rendimiento se obtiene con una mezcla <strong>~80% de ejemplos con distractores / ~20% con solo el documento oráculo</strong>. Si entrenas solo con oráculos, el modelo aprende a confiar en todos los fragmentos recuperados y pierde la capacidad de discriminar. Si entrenas solo con distractores, el modelo puede volverse excesivamente escéptico.
  </div>
```

## Frase del Resultado del Cap. 1 (RAFT)

```html
Entiendes cómo se construye un dataset RAFT y bajo qué condiciones merece el coste frente a RAG estándar.
```

## Etiqueta «✓ Ejecutable» del ejercicio

```html
<span class="exec-badge">✓ Ejecutable (requiere dependencias/API key)</span>
```
