
// ─── LAB REGISTRY ──────────────────────────────────────────────
// Central source of truth for all lab references.
// To update a lab name or anchor, change it here only.
const LAB_REGISTRY = {
  'lab-mod1': {
    anchor: 'lab-mod1',
    name: 'Lab Módulo 1',
    desc: 'Chunking, corpus obsoleto, embedding erróneo',
    caps: [1,2,3,4],
    color: '#dc2626'
  },
  'lab-mod2': {
    anchor: 'lab-mod2',
    name: 'Lab Módulo 2',
    desc: 'Retrieval híbrido, bucles de agente, prompt injection',
    caps: [5,6,7,9,10],
    color: '#dc2626'
  },
  'lab-cap8': {
    anchor: 'lab-cap8',
    name: 'Lab Cap. 8',
    desc: 'Prompt engineering frágil (4 casos)',
    caps: [8],
    color: '#dc2626'
  },
  'lab-mod3': {
    anchor: 'lab-mod3',
    name: 'Lab Módulo 3',
    desc: 'Degradación silenciosa, sándwich roto, versionado',
    caps: [11,12,13,14,15,16],
    color: '#dc2626'
  },
  'lab-mod4': {
    anchor: 'lab-mod4',
    name: 'Lab Módulo 4',
    desc: 'Portfolio, transición prematura',
    caps: [17,18,19],
    color: '#dc2626'
  },
  'lab-mod5': {
    anchor: 'lab-mod5',
    name: 'Lab Módulo 5',
    desc: 'Coherencia ≠ corrección, benchmarks engañosos',
    caps: [20],
    color: '#dc2626'
  }
};

// Map cap number → lab id
const CAP_TO_LAB = {};
Object.entries(LAB_REGISTRY).forEach(([id, lab]) => {
  lab.caps.forEach(cap => { CAP_TO_LAB[cap] = id; });
});

// Render all lab-ref elements
function renderLabRefs() {
  document.querySelectorAll('[data-lab-ref]').forEach(el => {
    const capNum = parseInt(el.getAttribute('data-lab-ref'));
    const labId = CAP_TO_LAB[capNum];
    if (!labId) return;
    const lab = LAB_REGISTRY[labId];
    el.innerHTML = `
      <div style="background:linear-gradient(135deg,rgba(220,38,38,0.08),rgba(220,38,38,0.04));border:1px solid rgba(220,38,38,0.2);padding:1.25rem 1.5rem;margin-top:2.5rem;display:flex;align-items:center;gap:1.25rem;">
        <div style="font-size:1.6rem;flex-shrink:0">🔴</div>
        <div>
          <div style="font-family:var(--ff-mono,monospace);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:#dc2626;margin-bottom:.3rem">// practica ahora</div>
          <div style="font-size:.95rem;font-weight:600;"><a href="#${lab.anchor}" style="color:#dc2626;text-decoration:none;">${lab.name} — ${lab.desc} →</a></div>
          <div style="font-size:.82rem;color:var(--text-muted,#64748b);margin-top:.2rem">Los errores de este capítulo tienen su laboratorio correspondiente. Practica antes de continuar.</div>
        </div>
      </div>`;
  });
}

document.addEventListener('DOMContentLoaded', renderLabRefs);
