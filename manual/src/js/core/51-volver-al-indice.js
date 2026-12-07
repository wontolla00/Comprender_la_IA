
(function() {
  var btn = document.getElementById('back-to-toc');
  if (!btn) return;
  window.addEventListener('scroll', function() {
    if (window.scrollY > 800) {
      btn.style.opacity = '0.85';
      btn.style.pointerEvents = 'auto';
    } else {
      btn.style.opacity = '0';
      btn.style.pointerEvents = 'none';
    }
  });
})();
