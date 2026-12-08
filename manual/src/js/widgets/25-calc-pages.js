
  (function() {
    function formatTime(secs) {
      if (secs < 60) return Math.round(secs) + 's';
      if (secs < 3600) return Math.round(secs / 60) + ' min';
      var h = Math.floor(secs / 3600), m = Math.round((secs % 3600) / 60);
      return h + 'h' + (m > 0 ? ' ' + m + 'min' : '');
    }

    function calcUpdate() {
      var pagesEl = document.getElementById('calc-pages');
      var speedEl = document.getElementById('calc-speed');
      if (!pagesEl || !speedEl) return;

      var pages = parseInt(pagesEl.value);
      var speed = parseInt(speedEl.value);

      document.getElementById('calc-pages-val').textContent = pages + ' páginas';

      var speedLabel = speed <= 3  ? 'tok/s (CPU lento)'    :
                       speed <= 10 ? 'tok/s (CPU local)'    :
                       speed <= 25 ? 'tok/s (GPU consumo)'  :
                                     'tok/s (GPU dedicada)';
      document.getElementById('calc-speed-val').textContent = speed + ' ' + speedLabel;

      // PageIndex: LLM calls for TOC detection (~200 tok output each)
      var piCalls = Math.max(5, Math.round(pages / 20) * 3);
      var piSecs  = piCalls * (200 / speed);
      document.getElementById('calc-pi').textContent = formatTime(piSecs);

      // LightRAG: 250 tok/page → chunks of 800 tok, ~400 output tok per chunk
      var chunks = Math.ceil(pages * 250 / 800);
      var lrSecs  = chunks * (400 / speed);
      document.getElementById('calc-lr').textContent = formatTime(lrSecs);

      // Hybrid = sequential PI + LR
      document.getElementById('calc-hyb').textContent = formatTime(piSecs + lrSecs);

      // Warning if LightRAG indexing > 2h
      document.getElementById('calc-warn').style.display = (lrSecs > 7200) ? 'block' : 'none';
    }

    // Attach listeners that fire on both drag (input) and release (change) — covers all browsers and mobile
    function attachSlider(id) {
      var el = document.getElementById(id);
      if (!el) return;
      el.addEventListener('input',  calcUpdate);
      el.addEventListener('change', calcUpdate);
    }

    // Run after DOM is ready
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', function() {
        attachSlider('calc-pages');
        attachSlider('calc-speed');
        calcUpdate();
      });
    } else {
      attachSlider('calc-pages');
      attachSlider('calc-speed');
      calcUpdate();
    }
  })();
  