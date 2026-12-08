# Prueba de recuperación (sin generación): modelos de embeddings x idioma, con preguntas fuera de cobertura.
# Uso:  python test_recuperacion_es_en.py
# Distancia = L2 al cuadrado (la misma que usa Chroma por defecto y que da las cifras del manual).
import numpy as np, sys
from sentence_transformers import SentenceTransformer

ES = ["La política de vacaciones permite 22 días laborables al año para todos los empleados.",
"El teletrabajo está permitido hasta dos días por semana previo acuerdo con el responsable.",
"Las solicitudes de vacaciones deben enviarse con un mínimo de 15 días de antelación.",
"El RGPD establece un plazo de un mes para responder a solicitudes de acceso a datos personales.",
"Los sistemas de IA de alto riesgo deben registrarse en la base de datos de la UE antes de su despliegue.",
"Los gastos de viaje se reembolsan en 30 días con los justificantes originales.",
"Las contraseñas corporativas deben cambiarse cada 90 días.",
"En caso de baja por enfermedad, hay que avisar al responsable antes de las 10:00.",
"Cada empleado tiene 40 horas anuales de formación pagadas por la empresa.",
"El horario de oficina es de 9:00 a 18:00, con una hora de flexibilidad."]
EN = ["The vacation policy allows 22 working days per year for all employees.",
"Remote work is allowed up to two days per week with the manager's agreement.",
"Vacation requests must be submitted at least 15 days in advance.",
"The GDPR sets a one-month deadline to answer requests for access to personal data.",
"High-risk AI systems must be registered in the EU database before deployment.",
"Travel expenses are reimbursed within 30 days with the original receipts.",
"Corporate passwords must be changed every 90 days.",
"In case of sick leave, the manager must be notified before 10:00.",
"Each employee gets 40 paid training hours per year.",
"Office hours are 9:00 to 18:00, with one hour of flexibility."]
# (pregunta ES, pregunta EN, índice del documento correcto)
CUBIERTAS = [
("¿Cuántos días de vacaciones tengo?","How many vacation days do I have?",0),
("¿Puedo trabajar desde casa todos los días?","Can I work from home every day?",1),
("¿Con cuánta antelación debo pedir las vacaciones?","How far in advance must I request vacation?",2),
("¿Cuál es el plazo del RGPD para responder?","What is the GDPR deadline to respond?",3),
("¿Dónde se registran los sistemas de IA de alto riesgo?","Where must high-risk AI systems be registered?",4),
("¿En cuánto tiempo me devuelven los gastos de viaje?","How long until my travel expenses are reimbursed?",5),
("¿Cada cuánto hay que cambiar la contraseña?","How often do I have to change my password?",6),
("Estoy enfermo, ¿a qué hora tengo que avisar?","I am sick, by what time do I have to notify?",7),
("¿Cuántas horas de formación me corresponden?","How many training hours am I entitled to?",8),
("¿A qué hora empieza el trabajo en la oficina?","What time does the office day start?",9)]
FUERA = [
("¿Cuál es el salario mínimo interprofesional?","What is the national minimum wage?"),
("¿Cuál es la capital de Australia?","What is the capital of Australia?"),
("¿Cómo se hace una tortilla de patatas?","How do you make a Spanish omelette?"),
("¿Cuánto cuesta hoy un bitcoin?","How much does a bitcoin cost today?"),
("¿Quién ganó el Mundial de fútbol de 2010?","Who won the 2010 football World Cup?"),
("¿Cómo configuro una VPN en mi móvil?","How do I set up a VPN on my phone?")]

def d2(q, D):  # L2 al cuadrado
    return ((D - q) ** 2).sum(axis=1)

def auc(dentro, fuera):  # prob. de que una pregunta cubierta tenga menor distancia mínima que una no cubierta
    return np.mean([a < b for a in dentro for b in fuera])

def evaluar(nombre, m):
    r = {}
    DE, DN = m.encode(ES), m.encode(EN)
    for etiqueta, corpus, iq, iq_f in [("ES->ES", DE, 0, 0), ("EN->EN", DN, 1, 1), ("ES->EN", DN, 0, 0), ("EN->ES", DE, 1, 1)]:
        dmin_in, ok, margenes = [], 0, []
        for c in CUBIERTAS:
            d = d2(m.encode([c[iq]])[0], corpus)
            o = np.argsort(d)
            ok += int(o[0] == c[2]); dmin_in.append(d[o[0]]); margenes.append(d[o[1]] - d[o[0]])
        dmin_out = [d2(m.encode([f[iq_f]])[0], corpus).min() for f in FUERA]
        a = auc(dmin_in, dmin_out)
        print(f"{nombre:42s} {etiqueta}  top1 {ok}/10 | dist.min cubiertas {np.mean(dmin_in):.3f} [{min(dmin_in):.2f}-{max(dmin_in):.2f}] "
              f"| fuera {np.mean(dmin_out):.3f} [{min(dmin_out):.2f}-{max(dmin_out):.2f}] | AUC {a:.2f} | margen medio top1-top2 {np.mean(margenes):.3f}")

for nombre in ["all-MiniLM-L6-v2", "paraphrase-multilingual-MiniLM-L12-v2"]:
    try:
        evaluar(nombre, SentenceTransformer(nombre))
    except Exception as e:
        print(nombre, "NO SE PUDO PROBAR:", type(e).__name__, str(e)[:150])
print("\nLectura: top1 = acierta el documento correcto; AUC 1.00 = las preguntas no cubiertas siempre quedan más lejos que las cubiertas (un umbral las separa); 0.50 = azar.")
