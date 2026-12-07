
function memUpdate() {
  var q1 = document.querySelector('input[name="ms1"]:checked');
  var q2 = document.querySelector('input[name="ms2"]:checked');
  var q3 = document.querySelector('input[name="ms3"]:checked');
  var q4 = document.querySelector('input[name="ms4"]:checked');
  if (!q1 || !q2 || !q3 || !q4) return;
  var v1=q1.value, v2=q2.value, v3=q3.value, v4=q4.value;
  var r = '';

  if (v1 === 'diario') {
    r = "<strong style='color:#60a5fa;font-size:1rem;'>📦 RAG vectorial estándar</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>El corpus cambia con demasiada frecuencia para amortizar ningún tipo de compilación. RAG vectorial con BM25 híbrido es la elección correcta. Prioriza la calidad del chunking y el modelo de embedding.</p>";
  } else if (v3 === 'si') {
    r = "<strong style='color:#34d399;font-size:1rem;'>📦 RAG vectorial + re-ranking</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>La trazabilidad exacta es un requisito. Solo RAG vectorial puede devolver el snippet exacto con su fuente. Wiki Memory y MEMO son incompatibles con requisitos de auditoría estrictos.</p>";
  } else if (v2 === 'puntual') {
    r = "<strong style='color:#60a5fa;font-size:1rem;'>📦 RAG vectorial estándar</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Para preguntas puntuales, el RAG vectorial con re-ranking es suficiente y más simple. La memoria compilada añade complejidad sin beneficio claro para este tipo de query.</p>";
  } else if (v2 === 'estructural' && v1 === 'estable') {
    r = "<strong style='color:#a78bfa;font-size:1rem;'>🗂 Wiki Memory</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Tu caso de uso es el ideal para Wiki Memory: corpus estable, preguntas de síntesis estructural, sin requisito de cita exacta. La wiki compila el conocimiento una vez y responde rápido en queries repetidas. Asegura auditoría periódica de las páginas generadas.</p>";
  } else if (v2 === 'multidoc' && v1 === 'estable' && v4 === 'si') {
    r = "<strong style='color:#fbbf24;font-size:1rem;'>🧠 MEMO</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Síntesis multi-documento con corpus estable y GPU disponible: MEMO es la arquitectura con mayor techo de calidad. Empieza con un MEMORY de 1.5B–3B con LoRA en 4-bit. Los benchmarks muestran +130% sobre HippoRAG2 en NarrativeQA.</p>";
  } else if (v2 === 'multidoc' && v1 === 'estable' && v4 === 'no') {
    r = "<strong style='color:#a78bfa;font-size:1rem;'>🗂 Wiki Memory como alternativa a MEMO</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Sin GPU para fine-tuning, Wiki Memory es el mejor compromiso disponible: consolida el corpus, mejora la síntesis multi-doc, y no requiere entrenamiento. La calidad será menor que MEMO pero el coste de implementación es radicalmente inferior.</p>";
  } else if (v2 === 'multidoc' && v1 === 'mensual') {
    r = "<strong style='color:#a78bfa;font-size:1rem;'>🗂 Wiki Memory + RAG como fallback</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Con actualizaciones mensuales, MEMO requeriría reentrenamiento frecuente. Wiki Memory con recompilación mensual es viable. Mantén RAG vectorial para las partes del corpus más dinámicas.</p>";
  } else {
    r = "<strong style='color:#60a5fa;font-size:1rem;'>📦 RAG vectorial estándar</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Para tu combinación de requisitos, RAG vectorial con búsqueda híbrida BM25+semántica y re-ranking ofrece el mejor equilibrio entre calidad, trazabilidad y coste de mantenimiento.</p>";
  }
  document.getElementById('mem-result').innerHTML = r;
}
