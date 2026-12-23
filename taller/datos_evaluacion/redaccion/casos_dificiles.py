# -*- coding: utf-8 -*-
"""Casos y textos difíciles para la prueba de extracción (plan: taller/Plan_prueba_extraccion_textos_dificiles.md).
Genera casos_dificiles_v1.json (150 casos de prueba, plantillas 1-3) y casos_dificiles_dev.json (los 90 casos
anteriores, plantilla 4, solo para ajustar prompts). Semilla fija, solo biblioteca estándar.
Uso:  python casos_dificiles.py --escribir     (genera, verifica y escribe los dos ficheros)
      python casos_dificiles.py --revision     (escribe revision_textos_dificiles.md: un texto por plantilla)"""
import hashlib, json, random, re, sys
import escenarios as E
import fase2_reglas as F

SEED = 20261223
TIPOS = ["T0", "T1", "T2", "T3", "T4", "T5", "T6", "T7"]
NOMBRE = {"T0": "control", "T1": "prosa libre", "T2": "distractores", "T3": "expresión indirecta",
          "T4": "corrección", "T5": "dato ausente", "T6": "contradicción", "T7": "realista"}
DOM = {
    "S1": dict(dist=[100, 200, 300, 450, 600, 800, 1000, 1200, 1500, 2000, 2500], ret=[i / 10 for i in range(56)],
               meteo=[0, 1, 2, 3], fest=[0, 1, 2], plazo=[2, 3, 4, 5, 6, 7]),
    "S2": dict(nfiles=[1, 2, 4, 8, 12, 20, 30, 45, 60, 80], cov=[20, 35, 50, 60, 70, 80, 90, 95], vier=[0, 1],
               edad=list(range(11)), rev=[0, 1, 2, 3]),
    "S3": dict(horas=[50, 150, 300, 500, 800, 1100, 1400, 1700, 2000], temp=[35, 45, 55, 65, 75, 85, 95],
               vib=[0, 1, 2, 3], edad=list(range(16)), aver=[0, 1, 2, 3, 4, 5]),
}

_U = ("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete "
      "dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete "
      "veintiocho veintinueve").split()
_D = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}
_C = {1: "ciento", 2: "doscientos", 3: "trescientos", 4: "cuatrocientos", 5: "quinientos", 6: "seiscientos",
      7: "setecientos", 8: "ochocientos", 9: "novecientos"}


def palabras(n):
    if n < 30:
        return _U[n]
    if n < 100:
        return _D[n // 10] + (f" y {_U[n % 10]}" if n % 10 else "")
    if n == 100:
        return "cien"
    if n < 1000:
        return _C[n // 100] + (f" {palabras(n % 100)}" if n % 100 else "")
    m, r = divmod(n, 1000)
    return ("mil" if m == 1 else f"{palabras(m)} mil") + (f" {palabras(r)}" if r else "")


def palabras_f(n):
    return re.sub(r"ientos\b", "ientas", palabras(n))


def num(v):
    """Número con coma decimal."""
    return (f"{v:g}").replace(".", ",")


def pl(v, uno, varios):
    return f"{num(v)} {uno if v == 1 else varios}"


def pw(v, uno, varios, fem=False):
    """Cantidad escrita con letra."""
    w = palabras(v)
    if v == 1:
        w = "una" if fem else "un"
    return f"{w} {uno if v == 1 else varios}"


def v(f0, f1, f2, f3):
    return [f0, f1, f2, f3]          # índices 0-2: plantillas de prueba; 3: plantilla de desarrollo


def hace(x):
    return "menos de un año (0 años)" if x == 0 else pl(x, "año", "años")


def meses(x):
    return "menos de un año (0 meses cumplidos)" if x == 0 else pl(x * 12, "mes", "meses")


# Cada dato: kw (palabras que solo aparecen al hablar de él), t0 (formal), inf (informal), ind (indirecto),
# cor(viejo, nuevo), con(otro) = segunda fuente incompatible, dis(x) = distractor con un valor que no cuenta.
S = {}
S["S1"] = dict(
    dist=dict(
        kw=r"\bkm\b|kil[oó]metr|\bmetros\b|distancia",
        t0=v(lambda x: f"El envío recorre {x} km.", lambda x: f"La distancia del envío es de {x} km.",
             lambda x: f"El destino está a {x} km.", lambda x: f"Distancia a cubrir: {x} km."),
        inf=v(lambda x: f"son {x} km de ruta", lambda x: f"el cliente está a unos {x} km, según medí",
              lambda x: f"hay que hacerse {x} kilómetros", lambda x: f"la cosa queda a {x} km de aquí"),
        ind=v(lambda x: f"la ruta mide {palabras(x)} kilómetros", lambda x: f"el recorrido son {x * 1000} metros",
              lambda x: f"de puerta a puerta, {palabras(x)} km", lambda x: f"en total, {x * 1000} metros de recorrido"),
        cor=v(lambda a, b: f"La distancia que os di ({a} km) estaba mal: son {b} km.",
              lambda a, b: f"Pensábamos que eran {a} km; corrijo, la ruta tiene {b} km.",
              lambda a, b: f"Cambio de almacén de salida: ya no son {a} kilómetros, ahora son {b} kilómetros.",
              lambda a, b: f"Donde puse {a} km, poned {b} km."),
        con=v(lambda x: f"En el albarán figura una distancia de {x} km.", lambda x: f"El planificador de rutas marca {x} km.",
              lambda x: f"Según la ficha del cliente son {x} kilómetros.", lambda x: f"El contrato habla de {x} km."),
        dis=v(lambda x: f"El porte de la semana pasada fue de {x} km y salió bien.", lambda x: f"Para comparar, la ruta a Burdeos son {x} km, pero no es esta.",
              lambda x: f"El camión viene de hacer {x} kilómetros en vacío.", lambda x: f"Otro cliente nuestro está a {x} km.")),
    ret=dict(
        kw=r"retras|demora",
        t0=v(lambda x: f"El retraso medio histórico del transportista es de {pl(x, 'día', 'días')}.",
             lambda x: f"El transportista acumula un retraso medio histórico de {pl(x, 'día', 'días')}.",
             lambda x: f"Históricamente, el transportista presenta {pl(x, 'día', 'días')} de retraso medio.",
             lambda x: f"Retraso medio histórico del transportista: {pl(x, 'día', 'días')}."),
        inf=v(lambda x: f"el transportista suele retrasarse {pl(x, 'día', 'días')} de media",
              lambda x: f"a esta gente le sale una demora media de {pl(x, 'día', 'días')}",
              lambda x: f"de media, los de la agencia van con {pl(x, 'día', 'días')} de retraso",
              lambda x: f"su histórico de retraso está en {pl(x, 'día', 'días')}"),
        ind=v(lambda x: f"su retraso medio es de {num(round(x * 24, 1))} horas",
              lambda x: "la demora media es de un día" if x == 1 else f"la demora media es de {palabras(int(x))}" + (f" coma {palabras(round(x * 10) % 10)}" if round(x * 10) % 10 else "") + " días",
              lambda x: f"de media se retrasan {num(round(x * 24, 1))} horas",
              lambda x: f"históricamente, demora de {num(round(x * 24, 1))} horas por envío"),
        cor=v(lambda a, b: f"El retraso medio que pasé, {pl(a, 'día', 'días')}, era antiguo; el actualizado es {pl(b, 'día', 'días')}.",
              lambda a, b: f"Rectifico la demora media del transportista: no {pl(a, 'día', 'días')}, sino {pl(b, 'día', 'días')}.",
              lambda a, b: f"Con los datos de este trimestre el retraso medio pasa de {num(a)} a {pl(b, 'día', 'días')}.",
              lambda a, b: f"Lo del retraso: borrad {pl(a, 'día', 'días')} y poned {pl(b, 'día', 'días')}."),
        con=v(lambda x: f"El informe de calidad da un retraso medio de {pl(x, 'día', 'días')}.",
              lambda x: f"En el portal de la agencia aparece una demora media de {pl(x, 'día', 'días')}.",
              lambda x: f"Compras tiene apuntado un retraso medio de {pl(x, 'día', 'días')}.",
              lambda x: f"La hoja de seguimiento indica {pl(x, 'día', 'días')} de retraso medio."),
        dis=v(lambda x: f"El otro transportista, el que descartamos, tenía {pl(x, 'día', 'días')} de retraso medio.",
              lambda x: f"El último envío concreto llegó con {pl(x, 'día', 'días')} de retraso, pero eso no es la media.",
              lambda x: f"El objetivo de retraso que quiere dirección es {pl(x, 'día', 'días')}.",
              lambda x: f"La media de retraso de todo el sector ronda los {pl(x, 'día', 'días')}.")),
    meteo=dict(
        kw=r"meteo|alerta",
        t0=v(lambda x: f"La alerta meteorológica en la ruta es de nivel {x} (escala de 0 a 3).",
             lambda x: f"Nivel de alerta meteorológica en la ruta, de 0 a 3: {x}.",
             lambda x: f"En la ruta hay alerta meteorológica de nivel {x} sobre 3.",
             lambda x: f"Alerta meteorológica de la ruta: {x} en una escala de 0 a 3."),
        inf=v(lambda x: f"ojo, hay alerta meteo de nivel {x} sobre 3", lambda x: f"la alerta por el tiempo en la ruta está en {x} (de 0 a 3)",
              lambda x: f"meteorología marca alerta {x} de 3 para el trayecto", lambda x: f"la alerta meteo de hoy es un {x} sobre 3"),
        ind=v(lambda x: "no hay ninguna alerta meteorológica" if x == 0 else f"la alerta meteorológica es de nivel {palabras(x)} sobre tres",
              lambda x: "cero alertas del tiempo: alerta meteo inexistente" if x == 0 else f"alerta meteo: {palabras(x)} en la escala de cero a tres",
              lambda x: "la ruta está libre de alerta meteorológica" if x == 0 else f"han puesto la alerta meteorológica en el escalón {palabras(x)} de tres",
              lambda x: "no tenemos alerta meteo de ningún nivel" if x == 0 else f"alerta meteorológica de grado {palabras(x)} (máximo tres)"),
        cor=v(lambda a, b: f"Actualización: la alerta meteorológica ya no es de nivel {a}, ha pasado a nivel {b}.",
              lambda a, b: f"La alerta meteo que os dije ({a}) ha cambiado; ahora es {b} sobre 3.",
              lambda a, b: f"Han revisado la alerta meteorológica de la ruta: antes nivel {a}, ahora nivel {b}.",
              lambda a, b: f"Corrección de la alerta meteo: poned {b} en lugar de {a}."),
        con=v(lambda x: f"En una web del tiempo aparece alerta meteorológica de nivel {x}.", lambda x: f"El boletín del conductor indica alerta meteo {x}.",
              lambda x: f"En el panel de tráfico figura alerta meteorológica {x} de 3.", lambda x: f"La app de la agencia marca alerta meteo nivel {x}."),
        dis=v(lambda x: f"En Sevilla hay alerta meteo de nivel {x}, pero no pasamos por allí.",
              lambda x: f"La alerta meteorológica de la semana pasada fue de nivel {x}.",
              lambda x: f"Para el mes que viene se prevé alerta meteo {x}, no nos afecta.",
              lambda x: f"El aviso es para otra ruta, con alerta meteorológica {x}.")),
    fest=dict(
        kw=r"festiv",
        t0=v(lambda x: f"Hay {pl(x, 'festivo', 'festivos')} en la ruta.", lambda x: f"El trayecto coincide con {pl(x, 'festivo', 'festivos')}.",
             lambda x: f"Festivos en la ruta: {x}.", lambda x: f"Número de festivos en la ruta: {x}."),
        inf=v(lambda x: "no pilla ningún festivo" if x == 0 else f"pilla {pl(x, 'festivo', 'festivos')}",
              lambda x: "festivos, ninguno" if x == 0 else f"hay {pl(x, 'festivo', 'festivos')} por medio",
              lambda x: "no nos cae ningún festivo" if x == 0 else f"nos cae{'n' if x > 1 else ''} {pl(x, 'festivo', 'festivos')}",
              lambda x: "de festivos, nada" if x == 0 else f"tenemos {pl(x, 'festivo', 'festivos')} en el camino"),
        ind=v(lambda x: "no hay ningún festivo" if x == 0 else f"hay {pw(x, 'día festivo', 'días festivos')}",
              lambda x: "el trayecto queda limpio de festivos" if x == 0 else f"el trayecto tropieza con {pw(x, 'festivo', 'festivos')}",
              lambda x: "ni un solo festivo en el recorrido" if x == 0 else f"{'es' if x == 1 else 'son'} {pw(x, 'festivo', 'festivos')} en el recorrido",
              lambda x: "ausencia total de festivos" if x == 0 else f"se cruzan {pw(x, 'festivo', 'festivos')}"),
        cor=v(lambda a, b: f"Me equivoqué con los festivos: no son {a}, son {b}.",
              lambda a, b: f"Han movido la fiesta local; los festivos pasan de {a} a {b}.",
              lambda a, b: f"Revisado el calendario: festivos en ruta, {b} (antes puse {a}).",
              lambda a, b: f"Corrijo festivos: {b}, no {a}."),
        con=v(lambda x: f"El calendario laboral de la agencia cuenta {pl(x, 'festivo', 'festivos')}.",
              lambda x: f"En el planificador {'sale' if x == 1 else 'salen'} {pl(x, 'festivo', 'festivos')}.",
              lambda x: f"El jefe de tráfico cuenta {pl(x, 'festivo', 'festivos')} en la ruta.",
              lambda x: f"La orden de transporte anota festivos: {x}."),
        dis=v(lambda x: f"El año pasado por estas fechas hubo {pl(x, 'festivo', 'festivos')}.",
              lambda x: f"La oficina central tiene {pl(x, 'festivo', 'festivos')} este mes, sin relación con la ruta.",
              lambda x: f"El porte anterior coincidió con {pl(x, 'festivo', 'festivos')}.",
              lambda x: f"En la ruta alternativa habría {pl(x, 'festivo', 'festivos')}, pero la hemos descartado.")),
    plazo=dict(
        kw=r"plazo|nos dan|prometid|comprometid",
        t0=v(lambda x: f"El plazo prometido es de {x} días.", lambda x: f"Se ha prometido un plazo de {x} días.",
             lambda x: f"El plazo comprometido con el cliente es de {x} días.", lambda x: f"Plazo prometido: {x} días."),
        inf=v(lambda x: f"nos dan {x} días", lambda x: f"le hemos prometido al cliente {x} días",
              lambda x: f"el plazo que tengo apuntado son {x} días", lambda x: f"hay comprometidos {x} días"),
        ind=v(lambda x: "el plazo prometido es de una semana" if x == 7 else f"el plazo prometido es de {palabras(x)} días",
              lambda x: f"nos dan {x * 24} horas", lambda x: f"hemos comprometido la llegada en {palabras(x)} días",
              lambda x: f"el plazo es de {x * 24} horas"),
        cor=v(lambda a, b: f"El plazo era de {a} días; el cliente lo ha dejado en {b} días.",
              lambda a, b: f"Ojo, cambia el plazo prometido: ya no son {a} días, son {b}.",
              lambda a, b: f"Renegociado el plazo: de {a} días pasamos a {b} días.",
              lambda a, b: f"Plazo corregido: {b} días (el {a} de antes no vale)."),
        con=v(lambda x: f"En el pedido consta un plazo de {x} días.", lambda x: f"Comercial dice que se le han prometido {x} días.",
              lambda x: f"El correo de confirmación habla de un plazo de {x} días.", lambda x: f"La orden interna recoge {x} días comprometidos."),
        dis=v(lambda x: f"El almacén tarda {x} días en preparar otros encargos.", lambda x: f"La factura vence a {x} días.",
              lambda x: f"A otro cliente le damos {x} días.", lambda x: f"La devolución de palés se hace en {x} días.")))

S["S2"] = dict(
    nfiles=dict(
        kw=r"fichero|archivo",
        t0=v(lambda x: f"El cambio modifica {pl(x, 'fichero', 'ficheros')}.", lambda x: f"Se han modificado {pl(x, 'fichero', 'ficheros')}." if x != 1 else "Se ha modificado 1 fichero.",
             lambda x: f"Ficheros modificados: {x}.", lambda x: f"El número de ficheros modificados es {x}."),
        inf=v(lambda x: f"toca {pl(x, 'fichero', 'ficheros')}", lambda x: f"en el diff {'sale' if x == 1 else 'salen'} {pl(x, 'archivo', 'archivos')}",
              lambda x: f"he cambiado {pl(x, 'fichero', 'ficheros')}", lambda x: f"{'es' if x == 1 else 'son'} {pl(x, 'archivo tocado', 'archivos tocados')}"),
        ind=v(lambda x: f"se modifica{'n' if x > 1 else ''} {pw(x, 'fichero', 'ficheros')}",
              lambda x: "afecta a una docena de ficheros" if x == 12 else f"afecta a {pw(x, 'fichero', 'ficheros')}",
              lambda x: f"el diff abarca {pw(x, 'archivo', 'archivos')}",
              lambda x: f"{'queda cambiado' if x == 1 else 'quedan cambiados'} {pw(x, 'archivo', 'archivos')}"),
        cor=v(lambda a, b: f"No son {pl(a, 'fichero', 'ficheros')}: tras el último commit, los ficheros modificados son {b}.",
              lambda a, b: f"Corrijo el número de archivos tocados: {b}, no {a}.",
              lambda a, b: f"Con el rebase, los ficheros modificados pasan de {a} a {b}.",
              lambda a, b: f"Ficheros: donde dije {a}, son {b}."),
        con=v(lambda x: f"La herramienta de código cuenta {pl(x, 'fichero modificado', 'ficheros modificados')}.",
              lambda x: f"El ticket declara {pl(x, 'archivo modificado', 'archivos modificados')}.",
              lambda x: f"El resumen del pipeline lista {pl(x, 'fichero', 'ficheros')}.",
              lambda x: f"En las notas de la versión constan {pl(x, 'archivo', 'archivos')}."),
        dis=v(lambda x: f"El módulo entero tiene {pl(x, 'fichero', 'ficheros')}.", lambda x: f"El cambio anterior tocó {pl(x, 'archivo', 'archivos')}.",
              lambda x: f"Quedan para otra entrega {pl(x, 'fichero', 'ficheros')}.", lambda x: f"El otro equipo ha modificado {pl(x, 'archivo', 'archivos')} en su servicio.")),
    cov=dict(
        kw=r"cobertura|\btests?\b|pruebas",
        t0=v(lambda x: f"La cobertura de tests es del {x} %.", lambda x: f"Los tests cubren el {x} % del código.",
             lambda x: f"Cobertura de tests: {x} %.", lambda x: f"El código tiene una cobertura de tests del {x} %."),
        inf=v(lambda x: f"la cobertura va por el {x} %", lambda x: f"de tests andamos en un {x} %",
              lambda x: f"las pruebas cubren un {x} %", lambda x: f"cobertura, {x} por ciento"),
        ind=v(lambda x: f"el {100 - x} % del código no tiene tests", lambda x: f"la cobertura de tests es del {palabras(x)} por ciento",
              lambda x: f"quedan sin pruebas {100 - x} de cada 100 líneas", lambda x: f"un {100 - x} % se queda sin cubrir por los tests"),
        cor=v(lambda a, b: f"La cobertura ya no es del {a} %: con los tests nuevos es del {b} %.",
              lambda a, b: f"Corrijo la cobertura de tests: {b} %, no {a} %.",
              lambda a, b: f"Al recalcular, la cobertura pasa del {a} % al {b} %.",
              lambda a, b: f"Cobertura actualizada: {b} % (el {a} % era de antes)."),
        con=v(lambda x: f"El informe del pipeline marca una cobertura del {x} %.", lambda x: f"El panel de calidad muestra un {x} % de cobertura.",
              lambda x: f"El ticket dice que los tests cubren el {x} %.", lambda x: f"El responsable de QA anota una cobertura del {x} %."),
        dis=v(lambda x: f"El objetivo de cobertura de la empresa es del {x} %.", lambda x: f"La cobertura media de los demás módulos es del {x} %.",
              lambda x: f"Hace un año las pruebas cubrían el {x} %.", lambda x: f"El servicio vecino tiene un {x} % de cobertura.")),
    vier=dict(
        kw=r"despleg|desplieg|viernes",
        t0=v(lambda x: "El despliegue se hace un viernes por la tarde." if x else "El despliegue se hace un martes por la mañana.",
             lambda x: "Se desplegará el viernes por la tarde." if x else "Se desplegará el miércoles por la mañana.",
             lambda x: f"Despliegue en viernes por la tarde: {'sí' if x else 'no'}.",
             lambda x: "El despliegue está previsto para un viernes por la tarde." if x else "El despliegue está previsto para un lunes por la mañana."),
        inf=v(lambda x: "lo desplegamos el viernes por la tarde" if x else "lo desplegamos el martes a media mañana",
              lambda x: "toca desplegar el viernes después de comer" if x else "toca desplegar el jueves a primera hora",
              lambda x: "el despliegue cae en viernes tarde" if x else "el despliegue cae en miércoles",
              lambda x: "vamos a desplegar el viernes por la tarde" if x else "vamos a desplegar el lunes por la mañana"),
        ind=v(lambda x: "el despliegue es el viernes a las 17:30" if x else "el despliegue es el viernes a las 8:00, antes de abrir",
              lambda x: "se despliega el último día laborable de la semana, sobre las seis de la tarde" if x else "se despliega el jueves sobre las seis de la tarde",
              lambda x: "desplegamos la tarde previa al fin de semana, viernes" if x else "desplegamos en plena mañana del martes, nada de viernes",
              lambda x: "despliegue el viernes a las 16:45" if x else "despliegue el viernes a las 9:15 de la mañana"),
        cor=v(lambda a, b: "Cambio de planes: el despliegue se adelanta al martes por la mañana; ya no es el viernes por la tarde." if a else "Cambio de planes: el despliegue se retrasa al viernes por la tarde; ya no es el martes.",
              lambda a, b: "Anulad lo del viernes tarde: desplegaremos el lunes por la mañana." if a else "Anulad la fecha anterior: desplegaremos el viernes por la tarde.",
              lambda a, b: "El despliegue se mueve de viernes tarde a miércoles." if a else "El despliegue se mueve de miércoles a viernes tarde.",
              lambda a, b: "Nueva fecha de despliegue: jueves por la mañana, no viernes." if a else "Nueva fecha de despliegue: viernes por la tarde."),
        con=v(lambda x: "El calendario de cambios fija el despliegue el viernes por la tarde." if x else "El calendario de cambios fija el despliegue el martes por la mañana.",
              lambda x: "El ticket programa el despliegue en viernes tarde." if x else "El ticket programa el despliegue en lunes por la mañana.",
              lambda x: "La invitación de la reunión anuncia despliegue el viernes por la tarde." if x else "La invitación de la reunión anuncia despliegue el miércoles por la mañana.",
              lambda x: "El canal de guardias avisa de despliegue el viernes por la tarde." if x else "El canal de guardias avisa de despliegue el jueves por la mañana."),
        dis=v(lambda x: "El viernes por la tarde hay una reunión de equipo, sin más.", lambda x: "El despliegue anterior, de otro servicio, fue un viernes por la tarde y ya está cerrado.",
              lambda x: "La demo para el cliente es el viernes por la tarde.", lambda x: "El viernes por la tarde caduca el certificado interno del portátil de Ana.")),
    edad=dict(
        kw=r"antig|se creó|creado",
        t0=v(lambda x: f"El módulo tiene una antigüedad de {pl(x, 'año', 'años')}.", lambda x: f"La antigüedad del módulo es de {pl(x, 'año', 'años')}.",
             lambda x: f"Antigüedad del módulo en años: {x}.", lambda x: f"Es un módulo con {pl(x, 'año', 'años')} de antigüedad."),
        inf=v(lambda x: f"el módulo tiene ya {pl(x, 'año', 'años')} de antigüedad", lambda x: f"es código creado hace {hace(x)}",
              lambda x: f"el módulo se creó hace {hace(x)}", lambda x: f"antigüedad del bicho, {pl(x, 'año', 'años')}"),
        ind=v(lambda x: f"el módulo se creó hace {meses(x)}", lambda x: f"su antigüedad es de {pw(x, 'año', 'años')}",
              lambda x: f"es código creado hace {meses(x)}", lambda x: f"antigüedad del módulo: {meses(x)}"),
        cor=v(lambda a, b: f"La antigüedad del módulo no es de {pl(a, 'año', 'años')}, sino de {b}: miré el repositorio equivocado.",
              lambda a, b: f"Corrijo: el módulo se creó hace {hace(b)}, no {a}.",
              lambda a, b: f"Antigüedad comprobada en el historial: {pl(b, 'año', 'años')} (antes dije {a}).",
              lambda a, b: f"Donde puse antigüedad {a}, es {b}."),
        con=v(lambda x: f"El inventario de servicios le da una antigüedad de {pl(x, 'año', 'años')}.",
              lambda x: f"Según la wiki, el módulo se creó hace {hace(x)}.",
              lambda x: f"El historial del repositorio indica una antigüedad de {pl(x, 'año', 'años')}.",
              lambda x: f"El catálogo interno lo marca como creado hace {hace(x)}."),
        dis=v(lambda x: f"La plataforma que lo aloja tiene {pl(x, 'año', 'años')}.", lambda x: f"Yo llevo {pl(x, 'año', 'años')} en el equipo.",
              lambda x: f"El contrato de soporte dura {pl(x, 'año', 'años')}.", lambda x: f"El servicio de pagos, que no tocamos, es de hace {hace(x)}.")),
    rev=dict(
        kw=r"\brevis",
        t0=v(lambda x: f"{'Ha' if x == 1 else 'Han'} revisado el cambio {pl(x, 'persona', 'personas')}.", lambda x: f"El cambio lo {'ha' if x == 1 else 'han'} revisado {pl(x, 'persona', 'personas')}.",
             lambda x: f"Personas que han revisado el cambio: {x}.", lambda x: f"Número de revisores del cambio: {x}."),
        inf=v(lambda x: "no lo ha revisado nadie" if x == 0 else f"lo ha{'n' if x > 1 else ''} revisado {pl(x, 'persona', 'personas')}",
              lambda x: "va sin revisión" if x == 0 else ("tiene 1 revisión, de un compañero" if x == 1 else f"tiene {x} revisiones de compañeros distintos"),
              lambda x: "nadie más lo ha revisado todavía" if x == 0 else f"ya pasó por {pl(x, 'revisor', 'revisores')}",
              lambda x: "cero revisores" if x == 0 else f"revisores que lo han mirado: {x}"),
        ind=v(lambda x: "nadie lo ha revisado" if x == 0 else "lo ha revisado Marta" if x == 1 else "lo han revisado " + ["", "", "Marta y Luis", "Marta, Luis y Nadia"][x],
              lambda x: "sale sin que ningún compañero lo haya revisado" if x == 0 else f"lo han revisado {pw(x, 'compañero', 'compañeros')}" if x > 1 else "lo ha revisado un compañero",
              lambda x: "la revisión está vacía: ninguna persona" if x == 0 else "figura como revisor Iván" if x == 1 else "figuran como revisores " + ["", "", "Iván y Sara", "Iván, Sara y Hugo"][x],
              lambda x: "no ha habido revisor alguno" if x == 0 else f"ha pasado la revisión de {pw(x, 'persona', 'personas', fem=True)}"),
        cor=v(lambda a, b: f"Actualizo las revisiones: ya no son {a}, las personas que lo han revisado son {b}.",
              lambda a, b: f"Corrijo los revisores: {b}, no {a}.",
              lambda a, b: f"Revisores: antes puse {a}; comprobado en la herramienta, {b}.",
              lambda a, b: f"Cambia el dato de revisión: antes {a}, ahora {pl(b, 'persona', 'personas')}."),
        con=v(lambda x: f"La herramienta registra {pl(x, 'revisor', 'revisores')}.", lambda x: f"El ticket indica revisiones hechas: {x}.",
              lambda x: f"El responsable afirma que lo han revisado {pl(x, 'persona', 'personas')}." if x != 1 else "El responsable afirma que lo ha revisado 1 persona.",
              lambda x: f"El informe de la entrega anota revisores: {x}."),
        dis=v(lambda x: f"La política pide {pl(x, 'revisor', 'revisores')} como mínimo.", lambda x: f"El cambio anterior tuvo {pl(x, 'revisor', 'revisores')}.",
              lambda x: f"De guardia {'está' if x == 1 else 'están'} {pl(x, 'persona', 'personas')}, sin relación con la revisión.", lambda x: f"Habíamos pedido revisión a {pl(x, 'persona', 'personas')} de otro equipo para el cambio siguiente.")))

S["S3"] = dict(
    horas=dict(
        kw=r"\bhoras\b|mantenimiento",
        t0=v(lambda x: f"Lleva {x} horas de uso desde el último mantenimiento.", lambda x: f"Desde el último mantenimiento acumula {x} horas de uso.",
             lambda x: f"Horas de uso desde el último mantenimiento: {x}.", lambda x: f"El contador marca {x} horas desde el último mantenimiento."),
        inf=v(lambda x: f"lleva {x} horas desde que le hicimos el mantenimiento", lambda x: f"desde la última puesta a punto van {x} horas",
              lambda x: f"ha currado {x} horas desde el mantenimiento", lambda x: f"de mantenimiento a hoy, {x} horas"),
        ind=v(lambda x: f"suma {palabras_f(x)} horas desde el último mantenimiento", lambda x: f"desde el mantenimiento ha funcionado {palabras_f(x)} horas",
              lambda x: f"son {x * 60} minutos de funcionamiento desde el mantenimiento", lambda x: f"en horas desde el mantenimiento: {palabras_f(x)}"),
        cor=v(lambda a, b: f"El contador estaba mal leído: no son {a} horas, son {b} horas desde el mantenimiento.",
              lambda a, b: f"Corrijo las horas de uso: {b}, no {a}.",
              lambda a, b: f"Hubo un mantenimiento sin apuntar; las horas pasan de {a} a {b}.",
              lambda a, b: f"Horas: donde puse {a}, son {b}."),
        con=v(lambda x: f"El parte de taller anota {x} horas desde el mantenimiento.", lambda x: f"El sistema de planta registra {x} horas de uso.",
              lambda x: f"El cuaderno del operario dice {x} horas.", lambda x: f"El historial de la máquina indica {x} horas desde la revisión de mantenimiento."),
        dis=v(lambda x: f"El plan preventivo se hace cada {x} horas.", lambda x: f"La máquina de al lado lleva {x} horas.",
              lambda x: f"El aceite aguanta {x} horas según el proveedor.", lambda x: f"El técnico tiene {x} horas de formación.")),
    temp=dict(
        kw=r"temperatura|°|grados",
        t0=v(lambda x: f"Su temperatura media de funcionamiento es de {x} °C.", lambda x: f"Trabaja a una temperatura media de {x} °C.",
             lambda x: f"Temperatura media de funcionamiento: {x} °C.", lambda x: f"La temperatura media registrada es de {x} °C."),
        inf=v(lambda x: f"se está moviendo a {x} grados de media", lambda x: f"de temperatura, unos {x} °C de media",
              lambda x: f"va a {x} grados de media", lambda x: f"la temperatura media ronda los {x} °C justos"),
        ind=v(lambda x: f"la temperatura media es de {palabras(x)} grados centígrados", lambda x: f"la temperatura media es de {round(x * 1.8 + 32)} °F",
              lambda x: f"funciona, de media, a {palabras(x)} grados", lambda x: f"temperatura media: {round(x * 1.8 + 32)} grados Fahrenheit"),
        cor=v(lambda a, b: f"La sonda marcaba mal: la temperatura media no es {a} °C sino {b} °C.",
              lambda a, b: f"Corrijo la temperatura media: {b} grados, no {a}.",
              lambda a, b: f"Recalibrada la sonda, la temperatura media pasa de {a} a {b} °C.",
              lambda a, b: f"Temperatura: poned {b} °C en lugar de {a} °C."),
        con=v(lambda x: f"La cámara térmica da una temperatura media de {x} °C.", lambda x: f"El autómata registra {x} grados de media.",
              lambda x: f"El parte de turno anota una temperatura media de {x} °C.", lambda x: f"El panel de la máquina muestra {x} °C de media."),
        dis=v(lambda x: f"La nave está a {x} grados.", lambda x: f"El límite de temperatura del fabricante es {x} °C.",
              lambda x: f"El aceite se cambia en frío, a {x} grados.", lambda x: f"El compresor vecino marca {x} °C.")),
    vib=dict(
        kw=r"vibr",
        t0=v(lambda x: f"El nivel de vibración es {x} (de 0 a 3).", lambda x: f"Vibración en nivel {x} sobre 3.",
             lambda x: f"Nivel de vibración, de 0 a 3: {x}.", lambda x: f"Presenta un nivel de vibración de {x} en una escala de 0 a 3."),
        inf=v(lambda x: f"la vibración está en {x} sobre 3", lambda x: f"de vibraciones la tengo en un {x} (máximo 3)",
              lambda x: f"vibra nivel {x} de 3", lambda x: f"el sensor de vibración dice {x}, sobre 3"),
        ind=v(lambda x: "no vibra nada: vibración cero" if x == 0 else f"la vibración es de {palabras(x)} sobre tres",
              lambda x: "vibración en el nivel mínimo de la escala de cero a tres" if x == 0 else f"vibración de grado {palabras(x)} en la escala de cero a tres",
              lambda x: "de vibración, nada en absoluto" if x == 0 else f"la vibración alcanza el escalón {palabras(x)} de tres",
              lambda x: "sin el menor rastro de vibración" if x == 0 else f"vibración: {palabras(x)} en una escala que llega a tres"),
        cor=v(lambda a, b: f"Tras medir otra vez, la vibración no es {a} sino {b}.",
              lambda a, b: f"Corrijo la vibración: {b}, no {a}.",
              lambda a, b: f"El sensor de vibración estaba flojo; de {a} pasa a {b}.",
              lambda a, b: f"Vibración: donde puse {a}, es {b}."),
        con=v(lambda x: f"El analizador portátil da vibración {x}.", lambda x: f"El sensor fijo marca un nivel de vibración {x}.",
              lambda x: f"El parte del operario señala vibración de nivel {x}.", lambda x: f"El informe de la contrata indica vibración {x}."),
        dis=v(lambda x: f"La prensa contigua tiene vibración {x}.", lambda x: f"El mes pasado, antes de cambiar el rodamiento de otra máquina, aquella vibraba a {x}.",
              lambda x: f"El umbral de alarma de vibración de la planta está en {x}.", lambda x: f"En la prueba de recepción de la bomba nueva la vibración fue {x}.")),
    edad=dict(
        kw=r"antig|comprad|instala|\bedad\b",
        t0=v(lambda x: f"La máquina tiene {pl(x, 'año', 'años')} de antigüedad.", lambda x: f"La edad de la máquina es de {pl(x, 'año', 'años')}.",
             lambda x: f"Antigüedad de la máquina en años: {x}.", lambda x: f"Es una máquina instalada hace {hace(x)}."),
        inf=v(lambda x: f"la máquina tiene ya {pl(x, 'año', 'años')} de antigüedad", lambda x: "la instalaron hace menos de un año: 0 años cumplidos" if x == 0 else f"la instalaron hace {hace(x)}",
              lambda x: "la compramos nueva hace menos de un año (antigüedad: 0 años)" if x == 0 else f"la compramos, comprada nueva, hace {hace(x)}", lambda x: f"de edad anda por los {pl(x, 'año', 'años')}"),
        ind=v(lambda x: "fue instalada este mismo año, así que cuenta cero años" if x == 0 else f"fue instalada hace {meses(x)}", lambda x: f"su antigüedad es de {pw(x, 'año', 'años')}",
              lambda x: "comprada nueva hace nada: ni un año cumplido" if x == 0 else f"comprada nueva hace {meses(x)}", lambda x: f"edad del equipo: {meses(x)}"),
        cor=v(lambda a, b: f"La antigüedad que di ({a}) es de otra unidad; esta tiene {pl(b, 'año', 'años')}.",
              lambda a, b: f"Corrijo: la máquina está instalada hace {hace(b)}, no {a}.",
              lambda a, b: f"Según la factura, la edad correcta es {b}, no {a}.",
              lambda a, b: f"Antigüedad: poned {b} en vez de {a}."),
        con=v(lambda x: f"La etiqueta del armario eléctrico apunta a una antigüedad de {pl(x, 'año', 'años')}.",
              lambda x: f"El inventario la da por instalada hace {hace(x)}.",
              lambda x: f"Contabilidad la tiene como comprada hace {hace(x)}.",
              lambda x: f"La ficha técnica indica una edad de {pl(x, 'año', 'años')}."),
        dis=v(lambda x: f"El motor de repuesto lleva {pl(x, 'año', 'años')} en el almacén.", lambda x: f"El operario tiene {pl(x, 'año', 'años')} de experiencia.",
              lambda x: f"La nave se construyó hace {hace(x)}.", lambda x: f"La garantía de la línea nueva es de {pl(x, 'año', 'años')}.")),
    aver=dict(
        kw=r"aver[ií]a|\bparadas?\b",
        t0=v(lambda x: f"Ha tenido {pl(x, 'avería', 'averías')} en los últimos 12 meses.", lambda x: f"En el último año ha sufrido {pl(x, 'avería', 'averías')}.",
             lambda x: f"Averías en los últimos 12 meses: {x}.", lambda x: f"Registra {pl(x, 'avería', 'averías')} en los últimos 12 meses."),
        inf=v(lambda x: "este último año no ha dado ni una avería" if x == 0 else f"este último año se ha averiado {x} {'vez' if x == 1 else 'veces'}: {pl(x, 'avería', 'averías')}",
              lambda x: "en doce meses, ninguna avería" if x == 0 else f"en doce meses nos ha dado {pl(x, 'avería', 'averías')}",
              lambda x: "no hemos tenido averías en el año" if x == 0 else f"llevamos {pl(x, 'avería', 'averías')} en el año móvil",
              lambda x: "cero paradas por avería en el año" if x == 0 else f"{pl(x, 'parada', 'paradas')} por avería en el año"),
        ind=v(lambda x: "no se ha averiado nunca en el último año: ninguna avería" if x == 0 else f"en el último año, {pw(x, 'avería', 'averías', fem=True)}",
              lambda x: "año limpio de averías" if x == 0 else f"ha habido {pw(x, 'parada', 'paradas', fem=True)} por rotura en doce meses",
              lambda x: "ni una sola avería desde hace un año" if x == 0 else f"desde hace un año acumula {pw(x, 'avería', 'averías', fem=True)}",
              lambda x: "doce meses sin una avería" if x == 0 else f"doce meses con {pw(x, 'avería', 'averías', fem=True)}"),
        cor=v(lambda a, b: f"Faltaba revisar el registro: las averías del año no son {a}, son {b}.",
              lambda a, b: f"Corrijo las averías: {b}, no {a}.",
              lambda a, b: f"Había partes mal registrados; las averías pasan de {a} a {b}.",
              lambda a, b: f"Averías: donde puse {a}, son {b}."),
        con=v(lambda x: f"El registro de mantenimiento correctivo anota averías en el año: {x}.".replace("de mantenimiento correctivo ", "de correctivos "),
              lambda x: f"El jefe de línea recuerda {pl(x, 'avería', 'averías')} este año.",
              lambda x: f"El informe anual refleja {pl(x, 'parada', 'paradas')} por avería.",
              lambda x: f"La aseguradora tiene declaradas {pl(x, 'avería', 'averías')} en el año."),
        dis=v(lambda x: f"La línea completa sumó {pl(x, 'avería', 'averías')} contando todas sus máquinas.", lambda x: f"Hace tres años tuvo {pl(x, 'avería', 'averías')}, ya fuera de periodo.",
              lambda x: f"El presupuesto prevé {pl(x, 'avería', 'averías')} para el año que viene.", lambda x: f"La máquina gemela ha tenido {pl(x, 'avería', 'averías')}.")))

# Saludos y despedidas (ninguno puede contener palabras de un dato)
MARCO = v(("Hola, os paso lo del caso de hoy.", "Un saludo."), ("Nota para quien lo recoja.", "Cualquier cosa me decís."),
          ("Te cuento lo que tengo.", "Gracias."), ("Apunte rápido.", "Avisad si falta algo."))
CAB_T0 = {"S1": "Ficha del caso.", "S2": "Ficha del caso.", "S3": "Ficha del caso."}


def may(s):
    s = s.strip()
    s = s[0].upper() + s[1:]
    return s if s.endswith((".", "!", "?")) else s + "."


def otro(rng, sid, k, val):
    """Valor del dominio claramente distinto de val."""
    d = DOM[sid][k]
    cand = [x for x in d if x != val and (k != "ret" or abs(x - val) >= 1.0)]
    return rng.choice(cand)


def construye(sid, tipo, p, x, rng, i):
    """texto, verdad, meta y evidencia de un caso x (params) en el tipo dado con la plantilla p (0-3)."""
    spec = S[sid]
    campos = list(spec)
    orden_rng = random.Random(f"{sid}|{tipo}|{p}")          # el orden de los datos es parte de la plantilla
    orden = campos[:]
    if tipo != "T0":
        orden_rng.shuffle(orden)
    verdad = {k: x[k] for k in campos}
    meta, ev = {"plantilla": f"{sid}-{tipo}-P{p + 1}"}, {}
    saludo, fin = MARCO[p]
    if tipo == "T0":
        ev = {k: spec[k]["t0"][p](x[k]) for k in campos}
        return " ".join([CAB_T0[sid]] + [ev[k] for k in orden]), verdad, meta, ev
    estilo = "ind" if tipo == "T3" else "inf"
    ev = {k: may(spec[k][estilo][p](x[k])) for k in campos}
    frases = [ev[k] for k in orden]
    if tipo in ("T1", "T3"):
        return "\n".join([saludo, " ".join(frases), fin]), verdad, meta, ev
    if tipo == "T2":
        dk = orden_rng.sample(campos, 3)
        meta["distractores"] = {}
        for n, k in enumerate(dk):
            val = otro(rng, sid, k, x[k])
            meta["distractores"][k] = val
            frases.insert(1 + 2 * n, spec[k]["dis"][p](val))
        return "\n".join([saludo, " ".join(frases), fin]), verdad, meta, ev
    if tipo == "T4":
        k = campos[(i + 1) % 5]
        viejo = otro(rng, sid, k, x[k])
        meta.update(campo=k, valor_antiguo=viejo)
        frases = [may(spec[k]["inf"][p](viejo)) if c == k else ev[c] for c in orden]
        ev[k] = spec[k]["cor"][p](viejo, x[k])
        return "\n".join([saludo, " ".join(frases), ev[k], fin]), verdad, meta, ev
    if tipo == "T5":
        k = campos[i % 5]
        meta.update(campo=k)
        verdad[k] = None
        ev.pop(k)
        return "\n".join([saludo, " ".join(ev[c] for c in orden if c != k), fin]), verdad, meta, ev
    if tipo == "T6":
        k = campos[(i + 2) % 5]
        seg = otro(rng, sid, k, x[k])
        meta.update(campo=k, valores=[x[k], seg])
        verdad[k] = "contradictorio"
        primera, segunda = ev[k], spec[k]["con"][p](seg)
        if rng.random() < 0.5:                                 # el orden de las dos fuentes no indica cuál vale
            primera, segunda = may(spec[k]["inf"][p](seg)), spec[k]["con"][p](x[k])
        frases = [primera if c == k else ev[c] for c in orden]
        ev[k] = primera + " " + segunda
        return "\n".join([saludo, " ".join(frases), segunda, fin]), verdad, meta, ev
    if tipo == "T7":
        k = campos[(i + 3) % 5]
        viejo = otro(rng, sid, k, x[k])
        meta.update(campo=k, valor_antiguo=viejo, distractores={})
        frases = [may(spec[k]["inf"][p](viejo)) if c == k else ev[c] for c in orden]
        for n, d in enumerate(orden_rng.sample([c for c in campos if c != k], 2)):
            val = otro(rng, sid, d, x[d])
            meta["distractores"][d] = val
            frases.insert(1 + 3 * n, spec[d]["dis"][p](val))
        ev[k] = spec[k]["cor"][p](viejo, x[k])
        return "\n".join(["--- Mensaje 1 ---", saludo, " ".join(frases[:4]), " ".join(frases[4:]), fin,
                          "--- Mensaje 2 (respuesta) ---", "Sobre lo anterior, un cambio.", ev[k], "Lo demás sigue igual."]), verdad, meta, ev
    raise ValueError(tipo)


def casos_nuevos(dev):
    """50 casos nuevos por escenario, estratificados por probabilidad y distintos de los 90 anteriores."""
    cuota = [9, 9, 8, 8, 8, 8]
    rng = random.Random(SEED)
    out = {}
    for sid, e in E.ESC.items():
        usados = [c["params"] for c in dev["escenarios"][sid]["casos"]]
        porb = [[] for _ in E.BINS]
        while sum(map(len, porb)) < sum(cuota):
            x = e["gen"](rng)
            pr = E.sig(e["z"](x))
            b = next(j for j, (lo, hi) in enumerate(E.BINS) if lo <= pr < hi or (hi == 1.0 and pr >= lo))
            if len(porb[b]) < cuota[b] and x not in usados and x not in porb[b]:
                porb[b].append(x)
        orden = [porb[b][j] for j in range(max(cuota)) for b in range(6) if j < len(porb[b])]
        out[sid] = [{"id": f"{sid}-N{j:02d}", "params": x} for j, x in enumerate(orden, 1)]
    return out


def arma(casos, plantillas, semilla):
    rng = random.Random(semilla)
    out = []
    for sid, cs in casos.items():
        for i, c in enumerate(cs):
            textos = {}
            for n, t in enumerate(TIPOS):
                p = plantillas[(i + n) % len(plantillas)]
                texto, verdad, meta, ev = construye(sid, t, p, c["params"], rng, i)
                textos[t] = {"texto": texto, "verdad": verdad, "meta": meta, "evidencia": ev}
            out.append({"id": c["id"], "esc": sid, "indice": i, "params": c["params"],
                        "puntos": F.puntos(sid, c["params"]), "prob": F.prob_regla(sid, c["params"]), "textos": textos})
    d = {"version": "v1", "semilla": semilla, "umbrales": [30, 50, 70], "casos": out}
    d["sha256"] = hashlib.sha256(json.dumps(d, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    return d


def verifica_frases():
    """Cada frase de un dato usa sus palabras y ninguna de otro, y valores distintos dan frases distintas."""
    fallos = []
    for sid, spec in S.items():
        for k, s in spec.items():
            for est in ("t0", "inf", "ind", "con"):
                for p, f in enumerate(s[est]):
                    vistas = {}
                    for val in DOM[sid][k]:
                        fr = f(val)
                        if fr in vistas:
                            fallos.append(f"{sid}.{k}.{est}[{p}] misma frase para {vistas[fr]} y {val}: {fr}")
                        vistas[fr] = val
                        if not re.search(s["kw"], fr, re.I):
                            fallos.append(f"{sid}.{k}.{est}[{p}] sin palabra propia: {fr}")
                        for o, so in spec.items():
                            if o != k and re.search(so["kw"], fr, re.I):
                                fallos.append(f"{sid}.{k}.{est}[{p}] usa palabra de {o}: {fr}")
        for k, s in spec.items():
            d = DOM[sid][k]
            for fr in [f(d[0], d[1]) for f in s["cor"]] + [f(x) for f in s["dis"] for x in d]:
                for o, so in spec.items():
                    if o != k and re.search(so["kw"], fr, re.I):
                        fallos.append(f"{sid}.{k} corrección o distractor usa palabra de {o}: {fr}")
        for m in MARCO:
            for o, so in spec.items():
                for fr in m + (CAB_T0[sid], "Sobre lo anterior, un cambio.", "Lo demás sigue igual."):
                    if re.search(so["kw"], fr, re.I):
                        fallos.append(f"{sid} marco usa palabra de {o}: {fr}")
    return sorted(set(fallos))


def verifica_casos(d):
    fallos = []
    for c in d["casos"]:
        spec = S[c["esc"]]
        for t, tx in c["textos"].items():
            for k, frase in tx["evidencia"].items():
                for trozo in ([frase] if tx["verdad"][k] != "contradictorio" else []):
                    if trozo not in tx["texto"]:
                        fallos.append(f"{c['id']} {t} {k}: la evidencia no está en el texto")
            if t == "T5":
                k = tx["meta"]["campo"]
                if re.search(spec[k]["kw"], tx["texto"], re.I):
                    fallos.append(f"{c['id']} T5 {k}: el dato ausente se menciona: {tx['texto']}")
    return fallos


def genera():
    base = json.load(open("escenarios_v1.json", encoding="utf-8"))
    viejos = {sid: [{"id": c["id"], "params": c["params"]} for c in s["casos"]] for sid, s in base["escenarios"].items()}
    test = arma(casos_nuevos(base), [0, 1, 2], SEED + 1)
    dev = arma(viejos, [3], SEED + 2)
    return test, dev


def revision(test):
    L = ["# Revisión de textos: un ejemplo por plantilla (72)\n",
         f"Casos de prueba, sha256 `{test['sha256'][:16]}`. Marca con una X los textos ambiguos o mal escritos, es decir, aquellos en los que una persona "
         "atenta podría dar otra respuesta que la esperada. Basta con los identificadores de las plantillas marcadas.\n",
         "Claves de la respuesta esperada: **S1** dist = distancia (km), ret = retraso medio del transportista (días), meteo = alerta (0-3), "
         "fest = festivos en la ruta, plazo = plazo prometido (días). **S2** nfiles = ficheros modificados, cov = cobertura de tests (%), "
         "vier = despliegue en viernes por la tarde (1 sí, 0 no), edad = antigüedad del módulo (años), rev = personas que lo han revisado. "
         "**S3** horas = horas desde el mantenimiento, temp = temperatura media (°C), vib = vibración (0-3), edad = edad de la máquina (años), "
         "aver = averías en 12 meses. «falta» = el dato no está; «contradictorio» = hay dos valores y nada dice cuál vale.\n"]
    vistos = set()
    for c in test["casos"]:
        for t, tx in c["textos"].items():
            pid = tx["meta"]["plantilla"]
            if pid not in vistos:
                vistos.add(pid)
    for pid in sorted(vistos):
        c, t, tx = next((c, t, tx) for c in test["casos"] for t, tx in c["textos"].items() if tx["meta"]["plantilla"] == pid)
        claves = "; ".join(f"{k} = {'falta' if val is None else val}" for k, val in tx["verdad"].items())
        L += [f"## {pid} · {NOMBRE[t]} · caso {c['id']}\n", "- [ ] ambiguo\n", "> " + tx["texto"].replace("\n", "  \n> ") + "\n",
              f"Respuesta esperada: {claves}\n"]
    return "\n".join(L), len(vistos)


if __name__ == "__main__":
    f = verifica_frases()
    if f:
        print("\n".join(f[:60]))
        raise SystemExit(f"{len(f)} fallos en las frases")
    test, dev = genera()
    f = verifica_casos(test) + verifica_casos(dev)
    if f:
        print("\n".join(f[:20]))
        raise SystemExit(f"{len(f)} fallos en los textos")
    if "--escribir" in sys.argv:
        for nom, d in (("casos_dificiles_v1.json", test), ("casos_dificiles_dev.json", dev)):
            json.dump(d, open(nom, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
            print(nom, len(d["casos"]), "casos,", len(d["casos"]) * len(TIPOS), "textos, sha256", d["sha256"][:16])
    if "--revision" in sys.argv:
        md, n = revision(test)
        open("revision_textos_dificiles.md", "w", encoding="utf-8", newline="\n").write(md)
        print("revision_textos_dificiles.md:", n, "plantillas")
