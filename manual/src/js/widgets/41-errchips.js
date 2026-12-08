
(function(){
 var E=[
  {s:"La respuesta contradice el fragmento recuperado",t:"Alucinación intrínseca",
   conf:"Faithfulness notablemente baja con Context Recall alto: el contexto era correcto y el modelo lo ignoró.",
   c:"Instrucción de grounding ausente o débil; el modelo tira de memoria de entrenamiento aunque el contexto esté presente.",
   sol:"Instrucción explícita de grounding, validación de faithfulness post-generación (NLI / RAGAS), temperatura baja en dominio factual.",
   ref:"§7.3 grounding falso · §13.4"},
  {s:"La respuesta introduce datos que no están ni en el corpus ni en los fragmentos",t:"Alucinación extrínseca",
   conf:"Faithfulness baja y el dato inventado no aparece en ningún fragmento recuperado; suele ser información «frecuente» del entrenamiento del modelo.",
   c:"El modelo completa desde memoria paramétrica; la pregunta está fuera de cobertura del corpus y no hay umbral de rechazo.",
   sol:"Instrucción de no extrapolar, umbral de rechazo («no tengo información suficiente») y monitorizar la tasa de «no sé» (§13.6).",
   ref:"§0.4 · §13.4"},
  {s:"El fragmento correcto existe en el corpus pero no se recupera",t:"Fallo de retrieval",
   conf:"Hit Rate@5 < 0.80 sobre el golden dataset; inspección manual confirma que el fragmento está en el corpus pero fuera del top-K.",
   c:"Embedding inadecuado al dominio o idioma, chunking que rompe el contexto, o término exacto (código, artículo) sin vía léxica.",
   sol:"Búsqueda híbrida BM25 + vectorial con RRF, revisar chunking y overlap, evaluar embedding de dominio (MTEB), re-ranking.",
   ref:"§6.1–6.3 · §7.1 fallo 3"},
  {s:"La respuesta es correcta pero deja parte de la pregunta sin cubrir",t:"Respuesta incompleta",
   conf:"Context Recall bajo: los fragmentos recuperados no contienen todo lo necesario, o K se queda corto.",
   c:"K demasiado bajo, chunks más pequeños que la unidad de sentido, o pregunta que cruza chunks o secciones.",
   sol:"Subir K con re-ranking, chunking jerárquico (padre→hijo) o semántico, query expansion para preguntas multi-parte.",
   ref:"§7.2 · §13.4"},
  {s:"La misma pregunta formulada de dos formas produce respuestas contradictorias",t:"Inconsistencia semántica",
   conf:"Prueba de robustez (§13.5): cinco paráfrasis de la misma pregunta; similitud coseno entre respuestas < 0.85.",
   c:"Alta sensibilidad al vocabulario de la query; retrieval inestable sin vía léxica ni normalización.",
   sol:"Búsqueda híbrida + query expansion, few-shot que fije el formato, medir estabilidad con 20+ ejecuciones (§8.4).",
   ref:"§13.4 · §13.5"},
  {s:"La calidad varía entre grupos de usuarios, idiomas o tipos de pregunta",t:"Sesgo de segmento",
   conf:"Evaluación estratificada sobre el golden dataset: brecha de calidad > 15% entre segmentos.",
   c:"Corpus con cobertura desigual (unos temas con 50 documentos, otros con 1) o embedding con sesgo hacia un segmento.",
   sol:"Auditoría de equidad (Fairlearn / AI Fairness 360), enriquecer el corpus en segmentos infrarrepresentados, estratificar el golden dataset.",
   ref:"§13.4 · §16.x"}
 ];
 var chips=document.getElementById("errChips"),det=document.getElementById("errDet");
 E.forEach(function(e,i){chips.insertAdjacentHTML("beforeend",'<button data-i="'+i+'">'+e.s+"</button>")});
 function paint(i){var e=E[i];
  det.innerHTML="<h4>"+e.t+"</h4>"+
   '<p><span class="k k-conf">Cómo se confirma</span>'+e.conf+"</p>"+
   '<p><span class="k k-causa">Causa raíz</span>'+e.c+"</p>"+
   '<p><span class="k k-sol">Solución</span>'+e.sol+"</p>"+
   '<p><span class="k k-ref">En el manual</span>'+e.ref+"</p>";
  chips.querySelectorAll("button").forEach(function(b,j){b.classList.toggle("on",j===i)});}
 chips.addEventListener("click",function(ev){var b=ev.target.closest("button");if(b)paint(+b.getAttribute("data-i"))});
 paint(0);
})();
