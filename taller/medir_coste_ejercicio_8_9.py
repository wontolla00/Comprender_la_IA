"""Mide tokens, llamadas y tiempo del EJERCICIO 1 de §8.9 (Comprender la IA) con un modelo local (Ollama).

Objetivo: sustituir la cifra "<$1 con gpt-4o-mini" por una medición. Es el único ejercicio
de §8.9 que llama a un LLM (los ejercicios 2-4 usan respuestas simuladas).

Uso (en tu máquina, con Ollama arrancado y el modelo descargado):
    pip install dspy tiktoken
    python taller/medir_coste_ejercicio_8_9.py --modelo qwen2.5:7b
    # opcional: tarifas vigentes en USD por millón de tokens, para estimar el coste con un modelo de pago
    python taller/medir_coste_ejercicio_8_9.py --modelo qwen2.5:7b --precio-entrada X --precio-salida Y

Salida: taller/datos_evaluacion/medicion_coste_ejercicio_8_9.json (se anota tal cual, también si sale mal).
Limitaciones: el recuento propio del modelo local no equivale al de gpt-4o-mini; por eso se recuenta
también con la codificación o200k_base de tiktoken (aproximación, no el recuento oficial del proveedor).
Evita modelos de razonamiento (p. ej. qwen3 con thinking): con max_tokens=200 se quedarían sin salida.
"""
import argparse, json, time, datetime, pathlib
import dspy
from dspy.teleprompt import BootstrapFewShot
from dspy.evaluate import Evaluate

HECHOS = [
    ("La garantía legal de un producto nuevo es de dos años desde la entrega.", "¿Cuántos años dura la garantía legal?", "dos años"),
    ("El plazo de desistimiento en compras a distancia es de catorce días.", "¿Cuántos días tiene el plazo de desistimiento?", "catorce días"),
    ("La sede de la empresa está en Madrid.", "¿Dónde está la sede de la empresa?", "madrid"),
    ("El soporte técnico atiende de lunes a viernes.", "¿Qué días atiende el soporte técnico?", "de lunes a viernes"),
    ("La factura se envía por correo electrónico.", "¿Cómo se envía la factura?", "por correo electrónico"),
    ("El pedido mínimo es de cincuenta unidades.", "¿Cuál es el pedido mínimo?", "cincuenta unidades"),
    ("El envío estándar tarda cinco días laborables.", "¿Cuánto tarda el envío estándar?", "cinco días laborables"),
    ("La contraseña debe tener al menos doce caracteres.", "¿Cuántos caracteres mínimos tiene la contraseña?", "doce caracteres"),
    ("Las copias de seguridad se hacen cada noche.", "¿Cada cuánto se hacen las copias de seguridad?", "cada noche"),
    ("El contrato tiene una duración de tres años.", "¿Cuánto dura el contrato?", "tres años"),
    ("La reunión semanal es los martes.", "¿Qué día es la reunión semanal?", "los martes"),
    ("El reembolso se tramita en diez días.", "¿En cuántos días se tramita el reembolso?", "diez días"),
    ("La licencia permite cinco usuarios.", "¿Cuántos usuarios permite la licencia?", "cinco usuarios"),
    ("El archivo máximo admitido pesa veinte megabytes.", "¿Cuánto pesa el archivo máximo admitido?", "veinte megabytes"),
    ("El horario de la tienda empieza a las nueve.", "¿A qué hora empieza el horario de la tienda?", "a las nueve"),
    ("El descuento para estudiantes es del quince por ciento.", "¿De cuánto es el descuento para estudiantes?", "quince por ciento"),
    ("La actualización se publica el primer lunes de cada mes.", "¿Cuándo se publica la actualización?", "el primer lunes de cada mes"),
    ("El cable incluido mide dos metros.", "¿Cuánto mide el cable incluido?", "dos metros"),
    ("El período de prueba gratuito es de treinta días.", "¿Cuánto dura el período de prueba gratuito?", "treinta días"),
    ("El nivel de servicio garantiza una disponibilidad del 99,9 por ciento.", "¿Qué disponibilidad garantiza el servicio?", "99,9 por ciento"),
]

def contar_tokens_o200k(textos):
    try:
        import tiktoken
        enc = tiktoken.get_encoding("o200k_base")
        return sum(len(enc.encode(t)) for t in textos)
    except Exception as e:
        return None

def texto_mensajes(entrada):
    msgs = entrada.get("messages") or []
    return "\n".join(str(m.get("content", "")) for m in msgs if isinstance(m, dict))

def texto_salidas(entrada):
    out = entrada.get("outputs") or []
    res = []
    for o in out:
        res.append(o if isinstance(o, str) else json.dumps(o, ensure_ascii=False, default=str))
    return "\n".join(res)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", required=True, help="nombre en Ollama, p. ej. qwen2.5:7b")
    ap.add_argument("--base", default="http://localhost:11434/v1", help="endpoint compatible con OpenAI de Ollama (termina en /v1)")
    ap.add_argument("--precio-entrada", type=float, default=None, help="USD por millón de tokens de entrada (tarifa vigente que tú consultes)")
    ap.add_argument("--precio-salida", type=float, default=None, help="USD por millón de tokens de salida")
    a = ap.parse_args()

    lm = dspy.LM(f"ollama_chat/{a.modelo}", api_base=a.base, api_key="ollama", max_tokens=200, cache=False)  # Ollama no usa clave; DSPy reciente rechaza la cadena vacía
    dspy.configure(lm=lm)

    dataset = [dspy.Example(contexto=c, pregunta=q, respuesta=r).with_inputs("contexto", "pregunta") for c, q, r in HECHOS]
    train, test = dataset[:15], dataset[15:]

    class RAGModule(dspy.Module):
        def __init__(self):
            super().__init__()
            self.responder = dspy.ChainOfThought("contexto, pregunta -> respuesta")
        def forward(self, contexto, pregunta):
            return self.responder(contexto=contexto, pregunta=pregunta)

    def metric_exactitud(example, prediction, trace=None):
        return example.respuesta.strip().lower() == prediction.respuesta.strip().lower()

    t0 = time.time()
    ev = Evaluate(devset=test, metric=metric_exactitud, num_threads=2)
    score_base = ev(RAGModule()).score
    t1 = time.time()
    opt = BootstrapFewShot(metric=metric_exactitud, max_bootstrapped_demos=3)
    modelo_opt = opt.compile(RAGModule(), trainset=train)
    t2 = time.time()
    score_opt = ev(modelo_opt).score
    t3 = time.time()

    hist = lm.history
    n_llamadas = len(hist)
    tok_in = sum((h.get("usage") or {}).get("prompt_tokens", 0) or 0 for h in hist)
    tok_out = sum((h.get("usage") or {}).get("completion_tokens", 0) or 0 for h in hist)
    o200_in = contar_tokens_o200k([texto_mensajes(h) for h in hist])
    o200_out = contar_tokens_o200k([texto_salidas(h) for h in hist])

    res = {
        "fecha": datetime.datetime.now().isoformat(timespec="seconds"),
        "modelo_local": a.modelo, "dspy": getattr(dspy, "__version__", "?"),
        "dataset": "20 hechos sintéticos (15 train / 5 test), respuestas cortas, métrica exacta",
        "llamadas_totales": n_llamadas,
        "tokens_modelo_local": {"entrada": tok_in, "salida": tok_out},
        "tokens_o200k_aprox": {"entrada": o200_in, "salida": o200_out},
        "exactitud_baseline_pct": score_base, "exactitud_optimizado_pct": score_opt,
        "segundos": {"baseline": round(t1 - t0, 1), "compile": round(t2 - t1, 1), "eval_opt": round(t3 - t2, 1), "total": round(t3 - t0, 1)},
    }
    if a.precio_entrada is not None and a.precio_salida is not None and o200_in is not None:
        res["coste_estimado_usd"] = round(o200_in / 1e6 * a.precio_entrada + o200_out / 1e6 * a.precio_salida, 6)
        res["tarifas_usadas_usd_por_millon"] = {"entrada": a.precio_entrada, "salida": a.precio_salida}
        res["aviso"] = "Estimación con recuento o200k aproximado y tarifas que has introducido tú; fecha la tarifa al anotarla."
    print(json.dumps(res, indent=2, ensure_ascii=False))
    destino = pathlib.Path(__file__).resolve().parent / "datos_evaluacion" / "medicion_coste_ejercicio_8_9.json"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    main()
