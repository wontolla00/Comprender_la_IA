
function clToggle(n) { /* handled by checkbox onchange */ }

function clUpdate() {
  var total = 6;
  var checked = 0;
  for (var i=1; i<=total; i++) {
    var cb = document.getElementById('cb-'+i);
    var lbl = document.getElementById('cl-'+i);
    if (cb.checked) {
      checked++;
      lbl.style.background = 'var(--green-light)';
      lbl.style.borderColor = 'var(--green)';
    } else {
      lbl.style.background = '';
      lbl.style.borderColor = 'var(--border)';
    }
  }
  document.getElementById('cl-progress').textContent = checked + ' / ' + total;
  var res = document.getElementById('cl-result');
  res.style.display = 'block';
  if (checked === total) {
    res.style.background = 'var(--green-light)';
    res.style.borderLeft = '4px solid var(--green)';
    res.style.color = 'var(--green)';
    res.textContent = '✅ Listo para el Cap. 5. Tienes las herramientas para tomar decisiones — no solo copiar configuraciones.';
  } else if (checked >= 4) {
    res.style.background = 'var(--yellow-light)';
    res.style.borderLeft = '4px solid var(--yellow)';
    res.style.color = 'var(--yellow)';
    res.textContent = '⚠ Casi. Revisa los puntos sin marcar antes de continuar — son los que más se usan en el diagnóstico de fine-tunes fallidos.';
  } else {
    res.style.background = 'var(--red-light)';
    res.style.borderLeft = '4px solid var(--red)';
    res.style.color = 'var(--red)';
    res.textContent = '🔴 Vuelve a las secciones correspondientes. Sin estos conceptos, el Cap. 5 te dejará con más preguntas que respuestas.';
  }
}
