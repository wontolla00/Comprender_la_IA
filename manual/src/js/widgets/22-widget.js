
  function rmShow(lang, i) {
    var pre = '#rm-' + lang + '-';
    for (var j = 0; j < 4; j++) {
      var p = document.querySelector(pre + 'p' + j);
      if (p) p.classList.toggle('rm-active', j === i);
    }
    var p4 = document.querySelector(pre + 'p4');
    if (p4) p4.classList.toggle('rm-active', i === 4);
    var tabs = document.querySelectorAll('#rag-mec-' + lang + ' .rm-tab');
    tabs.forEach(function(t, j) { t.classList.toggle('rm-active', j === i); });
  }
  