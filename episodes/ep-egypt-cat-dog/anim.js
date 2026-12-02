/* Odd Hours shot engine: camera with multiplane parallax + per-element tweens.
   Shared by storyboard (static at key time), lighting preview and the animatic. */
window.OH = (function () {
  const E = {
    lin: p => p,
    inout: p => p < .5 ? 2 * p * p : 1 - ((-2 * p + 2) ** 2) / 2,
    sine: p => -(Math.cos(Math.PI * p) - 1) / 2,
    out: p => 1 - (1 - p) ** 3,
    back: p => { const c = 1.7; return 1 + (c + 1) * ((p - 1) ** 3) + c * ((p - 1) ** 2); }
  };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  function parseTw(s) {
    return s.split(';').map(x => x.trim()).filter(Boolean).map(x => {
      const m = x.match(/^(\w+):([-\d.]+)>([-\d.]+)@([-\d.]+)-([-\d.]+)(?::(\w+))?$/);
      return m ? { p: m[1], a: +m[2], b: +m[3], t0: +m[4], t1: +m[5], e: E[m[6] || 'sine'] } : null;
    }).filter(Boolean);
  }
  function prep(root) {
    if (root._oh) return root._oh;
    const cam = (root.dataset.cam || '0 0 1>0 0 1').split('>').map(s => s.trim().split(/\s+/).map(Number));
    const layers = [...root.querySelectorAll('.L')].map(el => ({ el, d: +el.dataset.d }));
    const tws = [...root.querySelectorAll('[data-tw]')].map(el => ({
      el, list: parseTw(el.dataset.tw), or: (el.dataset.or || '0 0').split(' ').map(Number)
    }));
    root._oh = { cam, layers, tws, dur: +root.dataset.dur };
    return root._oh;
  }
  function set(root, t, opt) {
    const o = prep(root); opt = opt || {};
    const p = E.sine(clamp(t / o.dur, 0, 1));
    const [a, b] = o.cam;
    const hx = opt.still ? 0 : Math.sin(t * 0.9) * 0.8, hy = opt.still ? 0 : Math.cos(t * 0.7) * 0.6;
    const x = a[0] + (b[0] - a[0]) * p + hx, y = a[1] + (b[1] - a[1]) * p + hy, s = a[2] + (b[2] - a[2]) * p;
    for (const l of o.layers) {
      const k = l.d, S = 1 + (s - 1) * (0.35 + 0.65 * k);
      l.el.setAttribute('transform', `translate(270 480) scale(${S.toFixed(4)}) translate(${(-270 - x * k).toFixed(2)} ${(-480 - y * k).toFixed(2)})`);
    }
    for (const w of o.tws) {
      const v = { x: 0, y: 0, s: 1, sx: 1, sy: 1, r: 0 }; let tr = false, op = null, dash = null, wipe = null;
      for (const q of w.list) {
        // later entries of the same prop only take over once their window starts
        if (t < q.t0 && v['_' + q.p]) continue;
        const pp = q.e(clamp((t - q.t0) / Math.max(1e-3, q.t1 - q.t0), 0, 1));
        const val = q.a + (q.b - q.a) * pp;
        v['_' + q.p] = 1;
        if (q.p === 'o') op = val; else if (q.p === 'dash') dash = val; else if (q.p === 'w') wipe = val; else { v[q.p] = val; tr = true; }
      }
      if (tr) w.el.setAttribute('transform', `translate(${v.x} ${v.y}) translate(${w.or[0]} ${w.or[1]}) rotate(${v.r}) scale(${v.sx * v.s} ${v.sy * v.s}) translate(${-w.or[0]} ${-w.or[1]})`);
      if (op !== null) w.el.setAttribute('opacity', clamp(op, 0, 1).toFixed(3));
      if (dash !== null) w.el.setAttribute('stroke-dashoffset', dash.toFixed(4));
      if (wipe !== null) w.el.style.clipPath = `inset(-40% ${((1 - clamp(wipe, 0, 1)) * 100).toFixed(1)}% -40% -10%)`;
    }
  }
  return { set, prep, E, clamp };
})();
