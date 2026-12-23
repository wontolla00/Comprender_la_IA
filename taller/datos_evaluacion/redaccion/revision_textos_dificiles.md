# Revisión de textos: un ejemplo por plantilla (72)

Casos de prueba, sha256 `66af43cabcd917ed`. Marca con una X los textos ambiguos o mal escritos, es decir, aquellos en los que una persona atenta podría dar otra respuesta que la esperada. Basta con los identificadores de las plantillas marcadas.

Claves de la respuesta esperada: **S1** dist = distancia (km), ret = retraso medio del transportista (días), meteo = alerta (0-3), fest = festivos en la ruta, plazo = plazo prometido (días). **S2** nfiles = ficheros modificados, cov = cobertura de tests (%), vier = despliegue en viernes por la tarde (1 sí, 0 no), edad = antigüedad del módulo (años), rev = personas que lo han revisado. **S3** horas = horas desde el mantenimiento, temp = temperatura media (°C), vib = vibración (0-3), edad = edad de la máquina (años), aver = averías en 12 meses. «falta» = el dato no está; «contradictorio» = hay dos valores y nada dice cuál vale.

## S1-T0-P1 · control · caso S1-N01

- [ ] ambiguo

> Ficha del caso. El envío recorre 200 km. El retraso medio histórico del transportista es de 0,6 días. La alerta meteorológica en la ruta es de nivel 1 (escala de 0 a 3). Hay 2 festivos en la ruta. El plazo prometido es de 7 días.

Respuesta esperada: dist = 200; ret = 0.6; meteo = 1; fest = 2; plazo = 7

## S1-T0-P2 · control · caso S1-N02

- [ ] ambiguo

> Ficha del caso. La distancia del envío es de 600 km. El transportista acumula un retraso medio histórico de 2,8 días. Nivel de alerta meteorológica en la ruta, de 0 a 3: 2. El trayecto coincide con 0 festivos. Se ha prometido un plazo de 7 días.

Respuesta esperada: dist = 600; ret = 2.8; meteo = 2; fest = 0; plazo = 7

## S1-T0-P3 · control · caso S1-N03

- [ ] ambiguo

> Ficha del caso. El destino está a 450 km. Históricamente, el transportista presenta 2,1 días de retraso medio. En la ruta hay alerta meteorológica de nivel 3 sobre 3. Festivos en la ruta: 1. El plazo comprometido con el cliente es de 3 días.

Respuesta esperada: dist = 450; ret = 2.1; meteo = 3; fest = 1; plazo = 3

## S1-T1-P1 · prosa libre · caso S1-N03

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Ojo, hay alerta meteo de nivel 3 sobre 3. Son 450 km de ruta. El transportista suele retrasarse 2,1 días de media. Nos dan 3 días. Pilla 1 festivo.  
> Un saludo.

Respuesta esperada: dist = 450; ret = 2.1; meteo = 3; fest = 1; plazo = 3

## S1-T1-P2 · prosa libre · caso S1-N01

- [ ] ambiguo

> Nota para quien lo recoja.  
> A esta gente le sale una demora media de 0,6 días. Hay 2 festivos por medio. La alerta por el tiempo en la ruta está en 1 (de 0 a 3). El cliente está a unos 200 km, según medí. Le hemos prometido al cliente 7 días.  
> Cualquier cosa me decís.

Respuesta esperada: dist = 200; ret = 0.6; meteo = 1; fest = 2; plazo = 7

## S1-T1-P3 · prosa libre · caso S1-N02

- [ ] ambiguo

> Te cuento lo que tengo.  
> Hay que hacerse 600 kilómetros. El plazo que tengo apuntado son 7 días. Meteorología marca alerta 2 de 3 para el trayecto. No nos cae ningún festivo. De media, los de la agencia van con 2,8 días de retraso.  
> Gracias.

Respuesta esperada: dist = 600; ret = 2.8; meteo = 2; fest = 0; plazo = 7

## S1-T2-P1 · distractores · caso S1-N02

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> El transportista suele retrasarse 2,8 días de media. El porte de la semana pasada fue de 100 km y salió bien. Nos dan 7 días. El año pasado por estas fechas hubo 1 festivo. No pilla ningún festivo. El almacén tarda 3 días en preparar otros encargos. Ojo, hay alerta meteo de nivel 2 sobre 3. Son 600 km de ruta.  
> Un saludo.

Respuesta esperada: dist = 600; ret = 2.8; meteo = 2; fest = 0; plazo = 7

## S1-T2-P2 · distractores · caso S1-N03

- [ ] ambiguo

> Nota para quien lo recoja.  
> Hay 1 festivo por medio. Para comparar, la ruta a Burdeos son 2500 km, pero no es esta. Le hemos prometido al cliente 3 días. La alerta meteorológica de la semana pasada fue de nivel 2. El cliente está a unos 450 km, según medí. El último envío concreto llegó con 3,3 días de retraso, pero eso no es la media. La alerta por el tiempo en la ruta está en 3 (de 0 a 3). A esta gente le sale una demora media de 2,1 días.  
> Cualquier cosa me decís.

Respuesta esperada: dist = 450; ret = 2.1; meteo = 3; fest = 1; plazo = 3

## S1-T2-P3 · distractores · caso S1-N01

- [ ] ambiguo

> Te cuento lo que tengo.  
> Meteorología marca alerta 1 de 3 para el trayecto. El porte anterior coincidió con 0 festivos. De media, los de la agencia van con 0,6 días de retraso. El camión viene de hacer 1200 kilómetros en vacío. Hay que hacerse 200 kilómetros. A otro cliente le damos 5 días. Nos caen 2 festivos. El plazo que tengo apuntado son 7 días.  
> Gracias.

Respuesta esperada: dist = 200; ret = 0.6; meteo = 1; fest = 2; plazo = 7

## S1-T3-P1 · expresión indirecta · caso S1-N01

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Su retraso medio es de 14,4 horas. Hay dos días festivos. El plazo prometido es de una semana. La ruta mide doscientos kilómetros. La alerta meteorológica es de nivel uno sobre tres.  
> Un saludo.

Respuesta esperada: dist = 200; ret = 0.6; meteo = 1; fest = 2; plazo = 7

## S1-T3-P2 · expresión indirecta · caso S1-N02

- [ ] ambiguo

> Nota para quien lo recoja.  
> El trayecto queda limpio de festivos. El recorrido son 600000 metros. Alerta meteo: dos en la escala de cero a tres. Nos dan 168 horas. La demora media es de dos coma ocho días.  
> Cualquier cosa me decís.

Respuesta esperada: dist = 600; ret = 2.8; meteo = 2; fest = 0; plazo = 7

## S1-T3-P3 · expresión indirecta · caso S1-N03

- [ ] ambiguo

> Te cuento lo que tengo.  
> Es un festivo en el recorrido. Han puesto la alerta meteorológica en el escalón tres de tres. De puerta a puerta, cuatrocientos cincuenta km. De media se retrasan 50,4 horas. Hemos comprometido la llegada en tres días.  
> Gracias.

Respuesta esperada: dist = 450; ret = 2.1; meteo = 3; fest = 1; plazo = 3

## S1-T4-P1 · corrección · caso S1-N03

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> No pilla ningún festivo. Nos dan 3 días. Ojo, hay alerta meteo de nivel 3 sobre 3. El transportista suele retrasarse 2,1 días de media. Son 450 km de ruta.  
> Me equivoqué con los festivos: no son 0, son 1.  
> Un saludo.

Respuesta esperada: dist = 450; ret = 2.1; meteo = 3; fest = 1; plazo = 3

## S1-T4-P2 · corrección · caso S1-N01

- [ ] ambiguo

> Nota para quien lo recoja.  
> A esta gente le sale una demora media de 5,4 días. Hay 2 festivos por medio. El cliente está a unos 200 km, según medí. La alerta por el tiempo en la ruta está en 1 (de 0 a 3). Le hemos prometido al cliente 7 días.  
> Rectifico la demora media del transportista: no 5,4 días, sino 0,6 días.  
> Cualquier cosa me decís.

Respuesta esperada: dist = 200; ret = 0.6; meteo = 1; fest = 2; plazo = 7

## S1-T4-P3 · corrección · caso S1-N02

- [ ] ambiguo

> Te cuento lo que tengo.  
> Hay que hacerse 600 kilómetros. Meteorología marca alerta 0 de 3 para el trayecto. No nos cae ningún festivo. El plazo que tengo apuntado son 7 días. De media, los de la agencia van con 2,8 días de retraso.  
> Han revisado la alerta meteorológica de la ruta: antes nivel 0, ahora nivel 2.  
> Gracias.

Respuesta esperada: dist = 600; ret = 2.8; meteo = 2; fest = 0; plazo = 7

## S1-T5-P1 · dato ausente · caso S1-N02

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Nos dan 7 días. No pilla ningún festivo. Ojo, hay alerta meteo de nivel 2 sobre 3. Son 600 km de ruta.  
> Un saludo.

Respuesta esperada: dist = 600; ret = falta; meteo = 2; fest = 0; plazo = 7

## S1-T5-P2 · dato ausente · caso S1-N03

- [ ] ambiguo

> Nota para quien lo recoja.  
> A esta gente le sale una demora media de 2,1 días. Le hemos prometido al cliente 3 días. El cliente está a unos 450 km, según medí. Hay 1 festivo por medio.  
> Cualquier cosa me decís.

Respuesta esperada: dist = 450; ret = 2.1; meteo = falta; fest = 1; plazo = 3

## S1-T5-P3 · dato ausente · caso S1-N01

- [ ] ambiguo

> Te cuento lo que tengo.  
> Nos caen 2 festivos. El plazo que tengo apuntado son 7 días. Meteorología marca alerta 1 de 3 para el trayecto. De media, los de la agencia van con 0,6 días de retraso.  
> Gracias.

Respuesta esperada: dist = falta; ret = 0.6; meteo = 1; fest = 2; plazo = 7

## S1-T6-P1 · contradicción · caso S1-N01

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Ojo, hay alerta meteo de nivel 3 sobre 3. El transportista suele retrasarse 0,6 días de media. Nos dan 7 días. Pilla 2 festivos. Son 200 km de ruta.  
> En una web del tiempo aparece alerta meteorológica de nivel 1.  
> Un saludo.

Respuesta esperada: dist = 200; ret = 0.6; meteo = contradictorio; fest = 2; plazo = 7

## S1-T6-P2 · contradicción · caso S1-N02

- [ ] ambiguo

> Nota para quien lo recoja.  
> Le hemos prometido al cliente 7 días. El cliente está a unos 600 km, según medí. La alerta por el tiempo en la ruta está en 2 (de 0 a 3). A esta gente le sale una demora media de 2,8 días. Festivos, ninguno.  
> En el planificador sale 1 festivo.  
> Cualquier cosa me decís.

Respuesta esperada: dist = 600; ret = 2.8; meteo = 2; fest = contradictorio; plazo = 7

## S1-T6-P3 · contradicción · caso S1-N03

- [ ] ambiguo

> Te cuento lo que tengo.  
> Meteorología marca alerta 3 de 3 para el trayecto. El plazo que tengo apuntado son 6 días. Nos cae 1 festivo. Hay que hacerse 450 kilómetros. De media, los de la agencia van con 2,1 días de retraso.  
> El correo de confirmación habla de un plazo de 3 días.  
> Gracias.

Respuesta esperada: dist = 450; ret = 2.1; meteo = 3; fest = 1; plazo = contradictorio

## S1-T7-P1 · realista · caso S1-N03

- [ ] ambiguo

> --- Mensaje 1 ---  
> Hola, os paso lo del caso de hoy.  
> Nos dan 3 días. El año pasado por estas fechas hubo 2 festivos. Pilla 1 festivo. Son 300 km de ruta.  
> El otro transportista, el que descartamos, tenía 5,2 días de retraso medio. El transportista suele retrasarse 2,1 días de media. Ojo, hay alerta meteo de nivel 3 sobre 3.  
> Un saludo.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> La distancia que os di (300 km) estaba mal: son 450 km.  
> Lo demás sigue igual.

Respuesta esperada: dist = 450; ret = 2.1; meteo = 3; fest = 1; plazo = 3

## S1-T7-P2 · realista · caso S1-N01

- [ ] ambiguo

> --- Mensaje 1 ---  
> Nota para quien lo recoja.  
> Hay 1 festivo por medio. La factura vence a 6 días. La alerta por el tiempo en la ruta está en 1 (de 0 a 3). El cliente está a unos 200 km, según medí.  
> La alerta meteorológica de la semana pasada fue de nivel 0. A esta gente le sale una demora media de 0,6 días. Le hemos prometido al cliente 7 días.  
> Cualquier cosa me decís.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> Han movido la fiesta local; los festivos pasan de 1 a 2.  
> Lo demás sigue igual.

Respuesta esperada: dist = 200; ret = 0.6; meteo = 1; fest = 2; plazo = 7

## S1-T7-P3 · realista · caso S1-N02

- [ ] ambiguo

> --- Mensaje 1 ---  
> Te cuento lo que tengo.  
> Meteorología marca alerta 2 de 3 para el trayecto. El objetivo de retraso que quiere dirección es 3,9 días. No nos cae ningún festivo. De media, los de la agencia van con 2,8 días de retraso.  
> El porte anterior coincidió con 1 festivo. Hay que hacerse 600 kilómetros. El plazo que tengo apuntado son 4 días.  
> Gracias.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> Renegociado el plazo: de 4 días pasamos a 7 días.  
> Lo demás sigue igual.

Respuesta esperada: dist = 600; ret = 2.8; meteo = 2; fest = 0; plazo = 7

## S2-T0-P1 · control · caso S2-N01

- [ ] ambiguo

> Ficha del caso. El cambio modifica 1 fichero. La cobertura de tests es del 50 %. El despliegue se hace un martes por la mañana. El módulo tiene una antigüedad de 4 años. Ha revisado el cambio 1 persona.

Respuesta esperada: nfiles = 1; cov = 50; vier = 0; edad = 4; rev = 1

## S2-T0-P2 · control · caso S2-N02

- [ ] ambiguo

> Ficha del caso. Se han modificado 8 ficheros. Los tests cubren el 70 % del código. Se desplegará el viernes por la tarde. La antigüedad del módulo es de 3 años. El cambio lo ha revisado 1 persona.

Respuesta esperada: nfiles = 8; cov = 70; vier = 1; edad = 3; rev = 1

## S2-T0-P3 · control · caso S2-N03

- [ ] ambiguo

> Ficha del caso. Ficheros modificados: 20. Cobertura de tests: 60 %. Despliegue en viernes por la tarde: sí. Antigüedad del módulo en años: 2. Personas que han revisado el cambio: 1.

Respuesta esperada: nfiles = 20; cov = 60; vier = 1; edad = 2; rev = 1

## S2-T1-P1 · prosa libre · caso S2-N03

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Lo desplegamos el viernes por la tarde. Toca 20 ficheros. La cobertura va por el 60 %. Lo ha revisado 1 persona. El módulo tiene ya 2 años de antigüedad.  
> Un saludo.

Respuesta esperada: nfiles = 20; cov = 60; vier = 1; edad = 2; rev = 1

## S2-T1-P2 · prosa libre · caso S2-N01

- [ ] ambiguo

> Nota para quien lo recoja.  
> De tests andamos en un 50 %. Es código creado hace 4 años. Toca desplegar el jueves a primera hora. En el diff sale 1 archivo. Tiene 1 revisión, de un compañero.  
> Cualquier cosa me decís.

Respuesta esperada: nfiles = 1; cov = 50; vier = 0; edad = 4; rev = 1

## S2-T1-P3 · prosa libre · caso S2-N02

- [ ] ambiguo

> Te cuento lo que tengo.  
> El despliegue cae en viernes tarde. El módulo se creó hace 3 años. He cambiado 8 ficheros. Las pruebas cubren un 70 %. Ya pasó por 1 revisor.  
> Gracias.

Respuesta esperada: nfiles = 8; cov = 70; vier = 1; edad = 3; rev = 1

## S2-T2-P1 · distractores · caso S2-N02

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Toca 8 ficheros. La política pide 3 revisores como mínimo. La cobertura va por el 70 %. El módulo entero tiene 30 ficheros. El módulo tiene ya 3 años de antigüedad. La plataforma que lo aloja tiene 7 años. Lo desplegamos el viernes por la tarde. Lo ha revisado 1 persona.  
> Un saludo.

Respuesta esperada: nfiles = 8; cov = 70; vier = 1; edad = 3; rev = 1

## S2-T2-P2 · distractores · caso S2-N03

- [ ] ambiguo

> Nota para quien lo recoja.  
> Es código creado hace 2 años. Yo llevo 7 años en el equipo. De tests andamos en un 60 %. El despliegue anterior, de otro servicio, fue un viernes por la tarde y ya está cerrado. Tiene 1 revisión, de un compañero. La cobertura media de los demás módulos es del 90 %. En el diff salen 20 archivos. Toca desplegar el viernes después de comer.  
> Cualquier cosa me decís.

Respuesta esperada: nfiles = 20; cov = 60; vier = 1; edad = 2; rev = 1

## S2-T2-P3 · distractores · caso S2-N01

- [ ] ambiguo

> Te cuento lo que tengo.  
> Las pruebas cubren un 50 %. Quedan para otra entrega 8 ficheros. He cambiado 1 fichero. Hace un año las pruebas cubrían el 95 %. El despliegue cae en miércoles. El contrato de soporte dura 7 años. Ya pasó por 1 revisor. El módulo se creó hace 4 años.  
> Gracias.

Respuesta esperada: nfiles = 1; cov = 50; vier = 0; edad = 4; rev = 1

## S2-T3-P1 · expresión indirecta · caso S2-N01

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> El despliegue es el viernes a las 8:00, antes de abrir. Se modifica un fichero. El módulo se creó hace 48 meses. Lo ha revisado Marta. El 50 % del código no tiene tests.  
> Un saludo.

Respuesta esperada: nfiles = 1; cov = 50; vier = 0; edad = 4; rev = 1

## S2-T3-P2 · expresión indirecta · caso S2-N02

- [ ] ambiguo

> Nota para quien lo recoja.  
> Su antigüedad es de tres años. Afecta a ocho ficheros. Lo ha revisado un compañero. La cobertura de tests es del setenta por ciento. Se despliega el último día laborable de la semana, sobre las seis de la tarde.  
> Cualquier cosa me decís.

Respuesta esperada: nfiles = 8; cov = 70; vier = 1; edad = 3; rev = 1

## S2-T3-P3 · expresión indirecta · caso S2-N03

- [ ] ambiguo

> Te cuento lo que tengo.  
> Desplegamos la tarde previa al fin de semana, viernes. Figura como revisor Iván. Es código creado hace 24 meses. Quedan sin pruebas 40 de cada 100 líneas. El diff abarca veinte archivos.  
> Gracias.

Respuesta esperada: nfiles = 20; cov = 60; vier = 1; edad = 2; rev = 1

## S2-T4-P1 · corrección · caso S2-N03

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> La cobertura va por el 60 %. Lo desplegamos el viernes por la tarde. El módulo tiene ya 3 años de antigüedad. Toca 20 ficheros. Lo ha revisado 1 persona.  
> La antigüedad del módulo no es de 3 años, sino de 2: miré el repositorio equivocado.  
> Un saludo.

Respuesta esperada: nfiles = 20; cov = 60; vier = 1; edad = 2; rev = 1

## S2-T4-P2 · corrección · caso S2-N01

- [ ] ambiguo

> Nota para quien lo recoja.  
> De tests andamos en un 90 %. En el diff sale 1 archivo. Es código creado hace 4 años. Toca desplegar el jueves a primera hora. Tiene 1 revisión, de un compañero.  
> Corrijo la cobertura de tests: 50 %, no 90 %.  
> Cualquier cosa me decís.

Respuesta esperada: nfiles = 1; cov = 50; vier = 0; edad = 4; rev = 1

## S2-T4-P3 · corrección · caso S2-N02

- [ ] ambiguo

> Te cuento lo que tengo.  
> El despliegue cae en miércoles. Ya pasó por 1 revisor. El módulo se creó hace 3 años. Las pruebas cubren un 70 %. He cambiado 8 ficheros.  
> El despliegue se mueve de miércoles a viernes tarde.  
> Gracias.

Respuesta esperada: nfiles = 8; cov = 70; vier = 1; edad = 3; rev = 1

## S2-T5-P1 · dato ausente · caso S2-N02

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Lo desplegamos el viernes por la tarde. Toca 8 ficheros. El módulo tiene ya 3 años de antigüedad. Lo ha revisado 1 persona.  
> Un saludo.

Respuesta esperada: nfiles = 8; cov = falta; vier = 1; edad = 3; rev = 1

## S2-T5-P2 · dato ausente · caso S2-N03

- [ ] ambiguo

> Nota para quien lo recoja.  
> Es código creado hace 2 años. De tests andamos en un 60 %. Tiene 1 revisión, de un compañero. En el diff salen 20 archivos.  
> Cualquier cosa me decís.

Respuesta esperada: nfiles = 20; cov = 60; vier = falta; edad = 2; rev = 1

## S2-T5-P3 · dato ausente · caso S2-N01

- [ ] ambiguo

> Te cuento lo que tengo.  
> Ya pasó por 1 revisor. El módulo se creó hace 4 años. El despliegue cae en miércoles. Las pruebas cubren un 50 %.  
> Gracias.

Respuesta esperada: nfiles = falta; cov = 50; vier = 0; edad = 4; rev = 1

## S2-T6-P1 · contradicción · caso S2-N01

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Toca 1 fichero. Lo desplegamos el viernes por la tarde. La cobertura va por el 50 %. Lo ha revisado 1 persona. El módulo tiene ya 4 años de antigüedad.  
> El calendario de cambios fija el despliegue el martes por la mañana.  
> Un saludo.

Respuesta esperada: nfiles = 1; cov = 50; vier = contradictorio; edad = 4; rev = 1

## S2-T6-P2 · contradicción · caso S2-N02

- [ ] ambiguo

> Nota para quien lo recoja.  
> Es código creado hace 1 año. En el diff salen 8 archivos. Toca desplegar el viernes después de comer. De tests andamos en un 70 %. Tiene 1 revisión, de un compañero.  
> Según la wiki, el módulo se creó hace 3 años.  
> Cualquier cosa me decís.

Respuesta esperada: nfiles = 8; cov = 70; vier = 1; edad = contradictorio; rev = 1

## S2-T6-P3 · contradicción · caso S2-N03

- [ ] ambiguo

> Te cuento lo que tengo.  
> El módulo se creó hace 2 años. El despliegue cae en viernes tarde. Ya pasó por 1 revisor. He cambiado 20 ficheros. Las pruebas cubren un 60 %.  
> El responsable afirma que lo han revisado 2 personas.  
> Gracias.

Respuesta esperada: nfiles = 20; cov = 60; vier = 1; edad = 2; rev = contradictorio

## S2-T7-P1 · realista · caso S2-N03

- [ ] ambiguo

> --- Mensaje 1 ---  
> Hola, os paso lo del caso de hoy.  
> El módulo tiene ya 2 años de antigüedad. La política pide 3 revisores como mínimo. Lo ha revisado 1 persona. Toca 8 ficheros.  
> El viernes por la tarde hay una reunión de equipo, sin más. Lo desplegamos el viernes por la tarde. La cobertura va por el 60 %.  
> Un saludo.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> No son 8 ficheros: tras el último commit, los ficheros modificados son 20.  
> Lo demás sigue igual.

Respuesta esperada: nfiles = 20; cov = 60; vier = 1; edad = 2; rev = 1

## S2-T7-P2 · realista · caso S2-N01

- [ ] ambiguo

> --- Mensaje 1 ---  
> Nota para quien lo recoja.  
> De tests andamos en un 50 %. El cambio anterior tocó 30 archivos. Tiene 1 revisión, de un compañero. Es código creado hace 7 años.  
> El cambio anterior tuvo 2 revisores. En el diff sale 1 archivo. Toca desplegar el jueves a primera hora.  
> Cualquier cosa me decís.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> Corrijo: el módulo se creó hace 4 años, no 7.  
> Lo demás sigue igual.

Respuesta esperada: nfiles = 1; cov = 50; vier = 0; edad = 4; rev = 1

## S2-T7-P3 · realista · caso S2-N02

- [ ] ambiguo

> --- Mensaje 1 ---  
> Te cuento lo que tengo.  
> El módulo se creó hace 3 años. La demo para el cliente es el viernes por la tarde. El despliegue cae en viernes tarde. Ya pasó por 3 revisores.  
> Quedan para otra entrega 45 ficheros. He cambiado 8 ficheros. Las pruebas cubren un 70 %.  
> Gracias.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> Revisores: antes puse 3; comprobado en la herramienta, 1.  
> Lo demás sigue igual.

Respuesta esperada: nfiles = 8; cov = 70; vier = 1; edad = 3; rev = 1

## S3-T0-P1 · control · caso S3-N01

- [ ] ambiguo

> Ficha del caso. Lleva 1400 horas de uso desde el último mantenimiento. Su temperatura media de funcionamiento es de 35 °C. El nivel de vibración es 0 (de 0 a 3). La máquina tiene 0 años de antigüedad. Ha tenido 0 averías en los últimos 12 meses.

Respuesta esperada: horas = 1400; temp = 35; vib = 0; edad = 0; aver = 0

## S3-T0-P2 · control · caso S3-N02

- [ ] ambiguo

> Ficha del caso. Desde el último mantenimiento acumula 300 horas de uso. Trabaja a una temperatura media de 65 °C. Vibración en nivel 0 sobre 3. La edad de la máquina es de 3 años. En el último año ha sufrido 4 averías.

Respuesta esperada: horas = 300; temp = 65; vib = 0; edad = 3; aver = 4

## S3-T0-P3 · control · caso S3-N03

- [ ] ambiguo

> Ficha del caso. Horas de uso desde el último mantenimiento: 50. Temperatura media de funcionamiento: 85 °C. Nivel de vibración, de 0 a 3: 3. Antigüedad de la máquina en años: 4. Averías en los últimos 12 meses: 0.

Respuesta esperada: horas = 50; temp = 85; vib = 3; edad = 4; aver = 0

## S3-T1-P1 · prosa libre · caso S3-N03

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Este último año no ha dado ni una avería. La máquina tiene ya 4 años de antigüedad. Lleva 50 horas desde que le hicimos el mantenimiento. La vibración está en 3 sobre 3. Se está moviendo a 85 grados de media.  
> Un saludo.

Respuesta esperada: horas = 50; temp = 85; vib = 3; edad = 4; aver = 0

## S3-T1-P2 · prosa libre · caso S3-N01

- [ ] ambiguo

> Nota para quien lo recoja.  
> La instalaron hace menos de un año: 0 años cumplidos. En doce meses, ninguna avería. Desde la última puesta a punto van 1400 horas. De vibraciones la tengo en un 0 (máximo 3). De temperatura, unos 35 °C de media.  
> Cualquier cosa me decís.

Respuesta esperada: horas = 1400; temp = 35; vib = 0; edad = 0; aver = 0

## S3-T1-P3 · prosa libre · caso S3-N02

- [ ] ambiguo

> Te cuento lo que tengo.  
> Llevamos 4 averías en el año móvil. Va a 65 grados de media. Ha currado 300 horas desde el mantenimiento. La compramos, comprada nueva, hace 3 años. Vibra nivel 0 de 3.  
> Gracias.

Respuesta esperada: horas = 300; temp = 65; vib = 0; edad = 3; aver = 4

## S3-T2-P1 · distractores · caso S3-N02

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> La máquina tiene ya 3 años de antigüedad. El plan preventivo se hace cada 1100 horas. Lleva 300 horas desde que le hicimos el mantenimiento. La línea completa sumó 2 averías contando todas sus máquinas. Se está moviendo a 65 grados de media. La nave está a 55 grados. Este último año se ha averiado 4 veces: 4 averías. La vibración está en 0 sobre 3.  
> Un saludo.

Respuesta esperada: horas = 300; temp = 65; vib = 0; edad = 3; aver = 4

## S3-T2-P2 · distractores · caso S3-N03

- [ ] ambiguo

> Nota para quien lo recoja.  
> En doce meses, ninguna avería. El operario tiene 6 años de experiencia. De temperatura, unos 85 °C de media. El límite de temperatura del fabricante es 45 °C. La instalaron hace 4 años. La máquina de al lado lleva 500 horas. De vibraciones la tengo en un 3 (máximo 3). Desde la última puesta a punto van 50 horas.  
> Cualquier cosa me decís.

Respuesta esperada: horas = 50; temp = 85; vib = 3; edad = 4; aver = 0

## S3-T2-P3 · distractores · caso S3-N01

- [ ] ambiguo

> Te cuento lo que tengo.  
> Ha currado 1400 horas desde el mantenimiento. El umbral de alarma de vibración de la planta está en 2. Va a 35 grados de media. El aceite se cambia en frío, a 65 grados. Vibra nivel 0 de 3. La nave se construyó hace 2 años. La compramos nueva hace menos de un año (antigüedad: 0 años). No hemos tenido averías en el año.  
> Gracias.

Respuesta esperada: horas = 1400; temp = 35; vib = 0; edad = 0; aver = 0

## S3-T3-P1 · expresión indirecta · caso S3-N01

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> No se ha averiado nunca en el último año: ninguna avería. Suma mil cuatrocientas horas desde el último mantenimiento. No vibra nada: vibración cero. La temperatura media es de treinta y cinco grados centígrados. Fue instalada este mismo año, así que cuenta cero años.  
> Un saludo.

Respuesta esperada: horas = 1400; temp = 35; vib = 0; edad = 0; aver = 0

## S3-T3-P2 · expresión indirecta · caso S3-N02

- [ ] ambiguo

> Nota para quien lo recoja.  
> La temperatura media es de 149 °F. Vibración en el nivel mínimo de la escala de cero a tres. Desde el mantenimiento ha funcionado trescientas horas. Ha habido cuatro paradas por rotura en doce meses. Su antigüedad es de tres años.  
> Cualquier cosa me decís.

Respuesta esperada: horas = 300; temp = 65; vib = 0; edad = 3; aver = 4

## S3-T3-P3 · expresión indirecta · caso S3-N03

- [ ] ambiguo

> Te cuento lo que tengo.  
> La vibración alcanza el escalón tres de tres. Ni una sola avería desde hace un año. Funciona, de media, a ochenta y cinco grados. Son 3000 minutos de funcionamiento desde el mantenimiento. Comprada nueva hace 48 meses.  
> Gracias.

Respuesta esperada: horas = 50; temp = 85; vib = 3; edad = 4; aver = 0

## S3-T4-P1 · corrección · caso S3-N03

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Se está moviendo a 85 grados de media. Este último año no ha dado ni una avería. La vibración está en 3 sobre 3. Lleva 50 horas desde que le hicimos el mantenimiento. La máquina tiene ya 15 años de antigüedad.  
> La antigüedad que di (15) es de otra unidad; esta tiene 4 años.  
> Un saludo.

Respuesta esperada: horas = 50; temp = 85; vib = 3; edad = 4; aver = 0

## S3-T4-P2 · corrección · caso S3-N01

- [ ] ambiguo

> Nota para quien lo recoja.  
> Desde la última puesta a punto van 1400 horas. De temperatura, unos 55 °C de media. La instalaron hace menos de un año: 0 años cumplidos. De vibraciones la tengo en un 0 (máximo 3). En doce meses, ninguna avería.  
> Corrijo la temperatura media: 35 grados, no 55.  
> Cualquier cosa me decís.

Respuesta esperada: horas = 1400; temp = 35; vib = 0; edad = 0; aver = 0

## S3-T4-P3 · corrección · caso S3-N02

- [ ] ambiguo

> Te cuento lo que tengo.  
> La compramos, comprada nueva, hace 3 años. Ha currado 300 horas desde el mantenimiento. Vibra nivel 2 de 3. Llevamos 4 averías en el año móvil. Va a 65 grados de media.  
> El sensor de vibración estaba flojo; de 2 pasa a 0.  
> Gracias.

Respuesta esperada: horas = 300; temp = 65; vib = 0; edad = 3; aver = 4

## S3-T5-P1 · dato ausente · caso S3-N02

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Lleva 300 horas desde que le hicimos el mantenimiento. La vibración está en 0 sobre 3. La máquina tiene ya 3 años de antigüedad. Este último año se ha averiado 4 veces: 4 averías.  
> Un saludo.

Respuesta esperada: horas = 300; temp = falta; vib = 0; edad = 3; aver = 4

## S3-T5-P2 · dato ausente · caso S3-N03

- [ ] ambiguo

> Nota para quien lo recoja.  
> De temperatura, unos 85 °C de media. Desde la última puesta a punto van 50 horas. La instalaron hace 4 años. En doce meses, ninguna avería.  
> Cualquier cosa me decís.

Respuesta esperada: horas = 50; temp = 85; vib = falta; edad = 4; aver = 0

## S3-T5-P3 · dato ausente · caso S3-N01

- [ ] ambiguo

> Te cuento lo que tengo.  
> Vibra nivel 0 de 3. La compramos nueva hace menos de un año (antigüedad: 0 años). Va a 35 grados de media. No hemos tenido averías en el año.  
> Gracias.

Respuesta esperada: horas = falta; temp = 35; vib = 0; edad = 0; aver = 0

## S3-T6-P1 · contradicción · caso S3-N01

- [ ] ambiguo

> Hola, os paso lo del caso de hoy.  
> Este último año no ha dado ni una avería. Se está moviendo a 35 grados de media. La vibración está en 3 sobre 3. La máquina tiene ya 0 años de antigüedad. Lleva 1400 horas desde que le hicimos el mantenimiento.  
> El analizador portátil da vibración 0.  
> Un saludo.

Respuesta esperada: horas = 1400; temp = 35; vib = contradictorio; edad = 0; aver = 0

## S3-T6-P2 · contradicción · caso S3-N02

- [ ] ambiguo

> Nota para quien lo recoja.  
> En doce meses nos ha dado 4 averías. Desde la última puesta a punto van 300 horas. De temperatura, unos 65 °C de media. La instalaron hace 14 años. De vibraciones la tengo en un 0 (máximo 3).  
> El inventario la da por instalada hace 3 años.  
> Cualquier cosa me decís.

Respuesta esperada: horas = 300; temp = 65; vib = 0; edad = contradictorio; aver = 4

## S3-T6-P3 · contradicción · caso S3-N03

- [ ] ambiguo

> Te cuento lo que tengo.  
> Llevamos 4 averías en el año móvil. Ha currado 50 horas desde el mantenimiento. Vibra nivel 3 de 3. La compramos, comprada nueva, hace 4 años. Va a 85 grados de media.  
> El informe anual refleja 0 paradas por avería.  
> Gracias.

Respuesta esperada: horas = 50; temp = 85; vib = 3; edad = 4; aver = contradictorio

## S3-T7-P1 · realista · caso S3-N03

- [ ] ambiguo

> --- Mensaje 1 ---  
> Hola, os paso lo del caso de hoy.  
> Lleva 150 horas desde que le hicimos el mantenimiento. La prensa contigua tiene vibración 0. La máquina tiene ya 4 años de antigüedad. Se está moviendo a 85 grados de media.  
> La nave está a 75 grados. La vibración está en 3 sobre 3. Este último año no ha dado ni una avería.  
> Un saludo.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> El contador estaba mal leído: no son 150 horas, son 50 horas desde el mantenimiento.  
> Lo demás sigue igual.

Respuesta esperada: horas = 50; temp = 85; vib = 3; edad = 4; aver = 0

## S3-T7-P2 · realista · caso S3-N01

- [ ] ambiguo

> --- Mensaje 1 ---  
> Nota para quien lo recoja.  
> En doce meses, ninguna avería. El límite de temperatura del fabricante es 95 °C. Desde la última puesta a punto van 1400 horas. De temperatura, unos 35 °C de media.  
> Hace tres años tuvo 4 averías, ya fuera de periodo. De vibraciones la tengo en un 0 (máximo 3). La instalaron hace 12 años.  
> Cualquier cosa me decís.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> Corrijo: la máquina está instalada hace menos de un año (0 años), no 12.  
> Lo demás sigue igual.

Respuesta esperada: horas = 1400; temp = 35; vib = 0; edad = 0; aver = 0

## S3-T7-P3 · realista · caso S3-N02

- [ ] ambiguo

> --- Mensaje 1 ---  
> Te cuento lo que tengo.  
> La compramos, comprada nueva, hace 3 años. La nave se construyó hace 11 años. Va a 65 grados de media. Vibra nivel 0 de 3.  
> El aceite aguanta 150 horas según el proveedor. No hemos tenido averías en el año. Ha currado 300 horas desde el mantenimiento.  
> Gracias.  
> --- Mensaje 2 (respuesta) ---  
> Sobre lo anterior, un cambio.  
> Había partes mal registrados; las averías pasan de 0 a 4.  
> Lo demás sigue igual.

Respuesta esperada: horas = 300; temp = 65; vib = 0; edad = 3; aver = 4
