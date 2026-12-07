
function attnTab(tab) {
  ['gqa','swa','mla'].forEach(function(t) {
    document.getElementById('tab-'+t).style.display = t===tab ? 'block' : 'none';
    var btn = document.getElementById('btn-'+t);
    btn.style.background = t===tab ? 'var(--accent)' : 'var(--card-bg)';
    btn.style.color = t===tab ? 'white' : 'var(--muted)';
  });
}
