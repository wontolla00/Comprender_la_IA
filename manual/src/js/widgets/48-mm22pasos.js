
(function(){
  var F=[
   {i:"🖼️",n:"Imagen",d:"El pipeline arranca en un fichero JPEG/PNG. La primera decisión es resolución y modo de detalle: el modelo nunca ve la imagen «entera», ve lo que el encoder resuelve. Texto denso a baja resolución se convierte en parches ilegibles antes de que nadie pueda avisar."},
   {i:"🔲",n:"Patch encoder (ViT/CLIP)",d:"La imagen se divide en parches y cada uno se proyecta a un vector. Aquí se decide qué existe visualmente: lo que no queda resuelto a nivel de parche no existe para el modelo. Los fallos típicos de esta capa son OCR de manuscritos o fuentes inusuales (§22.2.2)."},
   {i:"🧩",n:"Visual tokens",d:"Los parches proyectados se convierten en tokens visuales que se concatenan al contexto y se facturan como input: 85 (low) o 765–1105 (high, según tamaño) por imagen en GPT-4o (§22.1). Este es el dato que duele en factura: una imagen cuesta lo que un artículo largo."},
   {i:"🤖",n:"LLM decoder (contexto mixto)",d:"El decoder aplica atención conjunta sobre tokens visuales y de texto. Límites sistemáticos documentados (§22.2.2): recuento preciso en imágenes densas, razonamiento espacial (izquierda/derecha, dentro/fuera) y consistencia entre ejecuciones con la misma imagen."},
   {i:"📝",n:"Respuesta (texto)",d:"La salida es texto, y con ella el riesgo cross-modal (§22.5.1): sesgo de confirmación visual — el modelo describe lo que el prompt sugiere y puede ignorar elementos visuales no mencionados. Si la imagen es evidencia (médica, legal, financiera), añade un segundo paso de verificación."}
  ];
  var box=document.getElementById("mm22Pasos"),det=document.getElementById("mm22Det"),sel=2;
  F.forEach(function(f,i){box.insertAdjacentHTML("beforeend",'<button data-i="'+i+'"><b>'+f.i+"</b>"+f.n+"</button>")});
  function paint(){
    det.innerHTML="<h4>"+F[sel].i+" Fase "+(sel+1)+" — "+F[sel].n+"</h4>"+F[sel].d;
    box.querySelectorAll("button").forEach(function(b,j){b.classList.toggle("on",j===sel)});
  }
  box.addEventListener("click",function(e){var b=e.target.closest("button");if(b){sel=+b.getAttribute("data-i");paint()}});
  paint();
  var n=document.getElementById("mm22N"),nv=document.getElementById("mm22Nv"),
      d=document.getElementById("mm22D");
  function calc(){
    var imgs=+n.value,tok=+d.value,total=imgs*tok,
        dia=total*5/1e6,mes=dia*30,
        pag=(tok*0.75)/500;
    nv.textContent=imgs;
    document.getElementById("mm22Tok").textContent=(total/1e6).toFixed(2)+" M";
    document.getElementById("mm22Dia").textContent="$"+dia.toFixed(2);
    document.getElementById("mm22Mes").textContent="$"+mes.toFixed(0);
    document.getElementById("mm22Eq").textContent="≈ "+pag.toFixed(1)+" pág.";
  }
  n.addEventListener("input",calc);d.addEventListener("change",calc);calc();
})();
