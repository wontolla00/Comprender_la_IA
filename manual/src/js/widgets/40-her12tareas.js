
(function(){
 var T=[
  {t:"Detectar desnudez explícita en una foto de perfil",ok:"Clasificador especializado (detector NSFW)",
   dato:"<50 ms · CPU · sin GPU",
   why:"Categoría visual binaria y bien definida: NudeNet o Falconsai clasifican sin 'comprender' la imagen. Es la tarea exacta para la que existen (§12.4b, §11.5b).",
   mal:"LLM multimodal (GPT-4o Vision, Claude, Gemini)",
   coste:"50–200× más caro y 10–20× más lento, con precisión equivalente o inferior en su dominio. El anti-patrón crítico de §12.4b."},
  {t:"Validar un IBAN y aplicar la regla de recargo",ok:"Reglas deterministas",
   dato:"<1 ms · código puro",
   why:"Checksum y reglas de negocio: mismo input, mismo output, auditable línea a línea. Es la Capa 3 del Patrón Sándwich (Cap. 12).",
   mal:"Cualquier modelo (LLM o clasificador)",
   coste:"Añade coste, latencia y no-determinismo a lo que código resuelve en microsegundos. En scoring o dinero, además viola la auditabilidad del AI Act."},
  {t:"Clasificar tickets en 8 categorías fijas, con argot del dominio",ok:"Clasificador especializado (BERT-family)",
   dato:"5–50 ms · CPU",
   why:"Categorías estables pero con comprensión semántica básica. Si falla con argot, Domain Adaptation continuo con texto sin etiquetar antes que fine-tuning (§12.4b).",
   mal:"Reglas puras, o LLM por defecto",
   coste:"Reglas: falla ante variantes no enumeradas. LLM: pagas 200–800 ms y tokens por una tarea estable que un clasificador resuelve en milisegundos."},
  {t:"Detectar grooming camuflado en lenguaje aparentemente normal",ok:"LLM generativo (few-shot con ejemplos frontera)",
   dato:"200–600 ms · GPU",
   why:"La señal está en el contexto, la intención y la táctica progresiva, no en palabras clave. Few-shot con razonamiento explícito en cada ejemplo (§8.4c).",
   mal:"Clasificador especializado o listas negras",
   coste:"Falsos negativos sistemáticos ante tácticas nuevas: el clasificador no ve contexto, y el grooming vive precisamente en él."},
  {t:"Análisis psicológico profundo de una conversación completa (patrones de captación)",ok:"Modelo de razonamiento, en cola asíncrona",
   dato:"2–8 s · GPU compartida · fuera del path interactivo",
   why:"Razonamiento multi-paso sobre el conjunto de la conversación. Solo para los casos marcados 'naranja' por las capas anteriores (§11.5b).",
   mal:"LLM estándar en el path crítico, o razonamiento para todo el tráfico",
   coste:"Estándar: profundidad insuficiente en casos límite. Razonamiento síncrono: latencia inaceptable y coste 3–10× sin justificación en el 90% del tráfico."},
  {t:"Bloquear expresiones de una lista negra dinámica",ok:"Reglas deterministas",
   dato:"<1 ms · sin modelo",
   why:"Coincidencia exacta sobre lista: no hay nada que comprender. Capa 1 de cualquier cascada de moderación.",
   mal:"Clasificador especializado",
   coste:"Un modelo entrenado para hacer matching exacto: coste y latencia sin ninguna ganancia."}
 ];
 var box=document.getElementById("her12Tareas"),det=document.getElementById("her12Det");
 T.forEach(function(t,i){box.insertAdjacentHTML("beforeend",'<button data-i="'+i+'">'+t.t+"</button>")});
 function paint(i){var t=T[i];
  det.innerHTML="<h4>"+t.t+"</h4>"+
   '<p><span class="k k-ok">Herramienta correcta</span>'+t.ok+"</p>"+
   '<p><span class="k k-dato">Latencia / coste</span>'+t.dato+"</p>"+
   '<p><span class="k k-dato">Por qué</span>'+t.why+"</p>"+
   '<p><span class="k k-mal">Elección errónea típica</span>'+t.mal+"</p>"+
   '<p><span class="k k-mal">Coste del error</span>'+t.coste+"</p>";
  box.querySelectorAll("button").forEach(function(b,j){b.classList.toggle("on",j===i)});}
 box.addEventListener("click",function(e){var b=e.target.closest("button");if(b)paint(+b.getAttribute("data-i"))});
 paint(0);
})();
