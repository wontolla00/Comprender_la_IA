
function fmt(n) {
  if (n >= 1e9) return (n/1e9).toFixed(2)+'B';
  if (n >= 1e6) return (n/1e6).toFixed(1)+'M';
  if (n >= 1e3) return (n/1e3).toFixed(1)+'K';
  return n.toString();
}

function loraCalc() {
  var d = parseInt(document.getElementById('lc-dim').value);
  var r = parseInt(document.getElementById('lc-r').value);
  var alpha = parseInt(document.getElementById('lc-alpha').value);

  document.getElementById('lc-r-val').textContent = r;
  document.getElementById('lc-alpha-val').textContent = alpha;

  var orig = d * d;
  var lora = 2 * d * r;
  var saving = ((1 - lora/orig)*100).toFixed(1);
  var scale = (alpha/r).toFixed(2);

  document.getElementById('lc-orig').textContent = fmt(orig);
  document.getElementById('lc-lora').textContent = fmt(lora);
  document.getElementById('lc-saving').textContent = saving + '%';
  document.getElementById('lc-scale').textContent = '×' + scale;

  // Diagnosis
  var diag = document.getElementById('lc-diagnosis');
  var sc = alpha/r;
  var msg = '';
  var cls = '';

  if (sc > 4) {
    cls = 'background:var(--red-light);border:1px solid var(--red);';
    msg = '⚠️ Multiplicador muy alto (×'+scale+'). El modelo aprenderá muy rápido al principio — riesgo de inestabilidad y de "olvidar" el preentrenamiento. Considera reducir α o aumentar r.';
  } else if (sc < 0.5) {
    cls = 'background:var(--yellow-light);border:1px solid var(--yellow);';
    msg = '⚠ Multiplicador muy bajo (×'+scale+'). El aprendizaje será muy lento. Con pocos datos puedes no ver mejora. Considera aumentar α o reducir r.';
  } else if (r <= 8 && sc >= 1 && sc <= 3) {
    cls = 'background:var(--green-light);border:1px solid var(--green);';
    msg = '✅ Configuración equilibrada. r='+r+' con α/r=×'+scale+' es el punto de partida recomendado para adaptación de dominio o estilo. Buen punto de inicio.';
  } else if (r >= 32 && sc >= 1 && sc <= 3) {
    cls = 'background:var(--teal-light);border:1px solid var(--teal);';
    msg = '🔬 r='+r+' es un rango alto. Asegúrate de tener suficientes datos (>20k ejemplos) y monitoriza el val loss — con pocos datos el riesgo de overfitting aumenta.';
  } else if (r == alpha) {
    cls = 'background:var(--accent-light);border:1px solid var(--accent);';
    msg = '✅ α=r (×1.0) — configuración conservadora. El update LoRA tiene la misma magnitud que si α fuera 1. Útil cuando quieres ajuste muy suave. Preferible para modelos grandes o datasets pequeños.';
  } else {
    cls = 'background:var(--accent-light);border:1px solid var(--accent);';
    msg = 'r='+r+', α='+alpha+' → multiplicador ×'+scale+'. Parámetros entrenables: '+fmt(lora)+' ('+saving+'% menos que el original).';
  }

  diag.setAttribute('style', 'padding:12px 16px;border-radius:8px;font-size:.8rem;line-height:1.6;color:var(--text);'+cls);
  diag.innerHTML = msg;
}
loraCalc();
