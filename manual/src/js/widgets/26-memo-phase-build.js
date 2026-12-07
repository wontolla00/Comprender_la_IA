
function memoTab(phase) {
  document.getElementById('memo-phase-build').style.display = phase === 'build' ? 'block' : 'none';
  document.getElementById('memo-phase-infer').style.display = phase === 'infer' ? 'block' : 'none';
  document.getElementById('memo-btn-build').style.background = phase === 'build' ? 'white' : 'rgba(255,255,255,.15)';
  document.getElementById('memo-btn-build').style.color = phase === 'build' ? '#0c4a6e' : 'white';
  document.getElementById('memo-btn-infer').style.background = phase === 'infer' ? 'white' : 'rgba(255,255,255,.15)';
  document.getElementById('memo-btn-infer').style.color = phase === 'infer' ? '#0c4a6e' : 'white';
}
