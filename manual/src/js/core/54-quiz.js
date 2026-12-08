
(function(){
  var state = {}; // {quizId: {answered: N, correct: N}}
  var restaurando = false;
  window.quizAnswer = function(quizId, qIdx, btn, isCorrect, feedback) {
    var opts = btn.parentElement.querySelectorAll('.quiz-opt');
    opts.forEach(function(o){ o.disabled = true; });
    var fb = btn.parentElement.nextElementSibling;
    if (isCorrect) {
      btn.classList.add('q-correct');
      fb.className = 'quiz-feedback q-ok';
    } else {
      btn.classList.add('q-wrong');
      opts.forEach(function(o){ if(o.dataset.correct==='true') o.classList.add('q-correct'); });
      fb.className = 'quiz-feedback q-ko';
    }
    fb.innerHTML = feedback;
    if (!state[quizId]) state[quizId] = {answered:0, correct:0, total:0};
    state[quizId].answered++;
    if (isCorrect) state[quizId].correct++;
    // Check if all questions answered
    var quizEl = document.getElementById(quizId);
    if (!quizEl) return;
    var allQ = quizEl.querySelectorAll('.quiz-opts');
    if (!restaurando) guardar(quizId, quizEl, allQ, btn);
    var totalQ = allQ.length;
    state[quizId].total = totalQ;
    var doneQ = 0;
    allQ.forEach(function(qOpts){ if(qOpts.querySelector(':disabled')) doneQ++; });
    var scoreEl = quizEl.querySelector('.quiz-cp-score');
    if (scoreEl) scoreEl.textContent = state[quizId].correct + '/' + doneQ + ' correctas';
    if (doneQ === totalQ) {
      var sumEl = quizEl.querySelector('.quiz-summary');
      if (sumEl) {
        var pct = state[quizId].correct / totalQ;
        sumEl.className = 'quiz-summary show ' + (pct === 1 ? 'all-ok' : pct >= 0.6 ? 'partial' : 'poor');
        sumEl.innerHTML = pct === 1
          ? '✅ Perfecto — puedes continuar con confianza.'
          : pct >= 0.6
          ? '🟡 ' + state[quizId].correct + ' de ' + totalQ + ' correctas. Revisa los conceptos marcados antes de continuar.'
          : '🔴 ' + state[quizId].correct + ' de ' + totalQ + ' correctas. Vuelve a leer la sección antes de continuar.';
      }
    }
  };

  // F4 · Persistencia: manual.quiz = {quizId: {intentadas, correctas, respuestas: {indiceDePregunta: indiceDeOpcion}}}
  function guardar(quizId, quizEl, allQ, btn){
    if (!window.ManualAlmacen) return;
    var q = Array.prototype.indexOf.call(allQ, btn.parentElement);
    var o = Array.prototype.indexOf.call(btn.parentElement.querySelectorAll('.quiz-opt'), btn);
    if (q < 0 || o < 0) return;
    var todo = ManualAlmacen.get('quiz', {});
    var r = todo[quizId] || {intentadas: 0, correctas: 0, respuestas: {}};
    r.respuestas[q] = o;
    r.intentadas = Object.keys(r.respuestas).length;
    r.correctas = state[quizId].correct;
    todo[quizId] = r; ManualAlmacen.set('quiz', todo);
  }
  function restaurar(){
    if (!window.ManualAlmacen) return;
    var todo = ManualAlmacen.get('quiz', {});
    restaurando = true;
    try {
      Object.keys(todo).forEach(function(quizId){
        var quizEl = document.getElementById(quizId); if (!quizEl) return;
        var allQ = quizEl.querySelectorAll('.quiz-opts'); var resp = todo[quizId].respuestas || {};
        Object.keys(resp).forEach(function(q){
          var opt = allQ[q] && allQ[q].querySelectorAll('.quiz-opt')[resp[q]];
          if (opt && !opt.disabled) opt.click();
        });
      });
    } catch (e) {}
    restaurando = false;
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', restaurar); else restaurar();
})();
