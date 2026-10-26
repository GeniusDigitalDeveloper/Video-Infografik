/* Shared manga/comic helpers for the Jalan Pulang scenes.
   Everything here is deterministic: seeded randomness only, no clocks. */
(function () {
  function rng(seed) {
    let s = seed >>> 0;
    return function () {
      s = (s + 0x6d2b79f5) | 0;
      let t = Math.imul(s ^ (s >>> 15), 1 | s);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // Manga focus lines (集中線): thin wedges converging on (cx, cy).
  function focusLines(cx, cy, n, r0, r1, seed, wMax) {
    const r = rng(seed);
    let d = "";
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2 + r() * 0.05;
      const w = (0.3 + r() * 0.7) * (wMax || 0.012);
      const inner = r0 * (0.85 + r() * 0.5);
      const p = (ang, rad) => [cx + Math.cos(ang) * rad, cy + Math.sin(ang) * rad];
      const [x1, y1] = p(a - w, r1);
      const [x2, y2] = p(a + w, r1);
      const [x3, y3] = p(a, inner);
      d += `M${x1.toFixed(1)} ${y1.toFixed(1)}L${x2.toFixed(1)} ${y2.toFixed(1)}L${x3.toFixed(1)} ${y3.toFixed(1)}Z`;
    }
    return d;
  }

  // Sun rays: n alternating wide wedges from the centre.
  function rays(cx, cy, n, r1) {
    let d = "";
    for (let i = 0; i < n; i++) {
      const a0 = (i / n) * Math.PI * 2;
      const a1 = a0 + (Math.PI / n) * 0.9;
      d += `M${cx} ${cy}L${(cx + Math.cos(a0) * r1).toFixed(1)} ${(cy + Math.sin(a0) * r1).toFixed(1)}L${(cx + Math.cos(a1) * r1).toFixed(1)} ${(cy + Math.sin(a1) * r1).toFixed(1)}Z`;
    }
    return d;
  }

  // Manga rain: slanted strokes over a w×h box.
  function rain(n, w, h, slant, seed) {
    const r = rng(seed);
    let d = "";
    for (let i = 0; i < n; i++) {
      const x = r() * (w + 400) - 200;
      const y = r() * h;
      const len = 60 + r() * 140;
      d += `M${x.toFixed(1)} ${y.toFixed(1)}l${(slant * len).toFixed(1)} ${len.toFixed(1)}`;
    }
    return d;
  }

  // Horizontal wind / speed lines.
  function speed(n, x0, x1, y0, y1, seed) {
    const r = rng(seed);
    let d = "";
    for (let i = 0; i < n; i++) {
      const y = y0 + r() * (y1 - y0);
      const xa = x0 + r() * (x1 - x0) * 0.6;
      const len = 80 + r() * 260;
      d += `M${xa.toFixed(1)} ${y.toFixed(1)}h${len.toFixed(1)}`;
    }
    return d;
  }

  // Line boil: step the turbulence seed 12 times a second so outlines wobble like hand-drawn ink.
  function boil(tl, turb, duration) {
    const proxy = { f: 0 };
    tl.to(
      proxy,
      {
        f: duration * 12,
        duration: duration,
        ease: "none",
        onUpdate: () => turb.setAttribute("seed", String(1 + (Math.floor(proxy.f) % 9))),
      },
      0,
    );
  }

  // The traveller, always seen from behind. Origin at the feet, drawn upward.
  // pose: "stand" | "sit" | "kneel"
  function hero(p, pose, o) {
    const fill = (o && o.fill) || "var(--ink)";
    const rim = (o && o.rim) || "var(--paper)";
    const sw = (o && o.sw) || 6;
    const g = `fill="${fill}" stroke="${rim}" stroke-width="${sw}" stroke-linejoin="round"`;
    const hair =
      "M-46 -330 L-56 -354 L-40 -350 L-50 -380 L-27 -366 L-24 -394 L-6 -372 L4 -400 L16 -372 L35 -391 L32 -364 L54 -373 L45 -348 L58 -338 L45 -326 Q40 -298 0 -294 Q-40 -298 -46 -330 Z";
    if (pose === "sit" || pose === "kneel") {
      // Hunched, seen from behind: rounded back, head sunk between the shoulders, elbows out.
      const soles =
        pose === "kneel"
          ? `<path ${g} d="M-92 -26 Q-96 6 -64 6 L-26 6 Q-12 6 -16 -26 Z"/><path ${g} d="M92 -26 Q96 6 64 6 L26 6 Q12 6 16 -26 Z"/>`
          : "";
      return `
      <g id="${p}-body">
        ${soles}
        <path ${g} d="M-102 -118 Q-136 -112 -132 -76 Q-126 -48 -98 -58 Z"/>
        <path ${g} d="M102 -118 Q136 -112 132 -76 Q126 -48 98 -58 Z"/>
        <path id="${p}-torso" ${g} d="M-58 -196 Q-92 -190 -102 -150 L-118 -42 Q-120 -18 -96 -18 L96 -18 Q120 -18 118 -42 L102 -150 Q92 -190 58 -196 Q30 -204 0 -204 Q-30 -204 -58 -196 Z"/>
        <path d="M-40 -150 Q0 -136 40 -150" fill="none" stroke="${rim}" stroke-width="${sw * 0.7}" stroke-linecap="round"/>
        <path d="M0 -120 V-40" fill="none" stroke="${rim}" stroke-width="${sw * 0.6}" stroke-linecap="round" opacity="0.7"/>
        <g id="${p}-head"><path ${g} d="${hair}" transform="translate(0 122)"/></g>
      </g>`;
    }
    return `
      <g id="${p}-body">
        <g id="${p}-legL"><path ${g} d="M-56 -146 L-54 -14 Q-56 4 -38 4 L-12 4 Q-4 2 -6 -14 L-4 -146 Z"/></g>
        <g id="${p}-legR"><path ${g} d="M4 -146 L6 -14 Q4 2 12 4 L38 4 Q56 4 54 -14 L56 -146 Z"/></g>
        <g id="${p}-upper">
          <g id="${p}-armL"><path ${g} d="M-64 -278 Q-94 -272 -94 -240 L-98 -160 Q-98 -142 -84 -142 Q-72 -142 -72 -160 L-68 -240 Z"/></g>
          <g id="${p}-armR"><path ${g} d="M64 -278 Q94 -272 94 -240 L98 -160 Q98 -142 84 -142 Q72 -142 72 -160 L68 -240 Z"/></g>
          <path id="${p}-torso" ${g} d="M-62 -284 Q-72 -282 -76 -258 L-80 -152 Q-80 -136 -64 -136 L64 -136 Q80 -136 80 -152 L76 -258 Q72 -282 62 -284 Q30 -294 0 -294 Q-30 -294 -62 -284 Z"/>
          <rect ${g} x="-48" y="-268" width="96" height="112" rx="24"/>
          <path d="M-30 -226 H30" stroke="${rim}" stroke-width="${sw * 0.7}" stroke-linecap="round"/>
          <path d="M-44 -286 Q0 -270 44 -286" fill="none" stroke="${rim}" stroke-width="${sw * 0.7}" stroke-linecap="round"/>
          <g id="${p}-head"><path ${g} d="${hair}"/></g>
        </g>
      </g>`;
  }

  // A walk cycle seen from behind: legs lift in turn, the body bobs. Finite repeats only.
  function walk(tl, p, from, to, step) {
    const n = Math.max(1, Math.floor((to - from) / step));
    const q = (s) => document.querySelector(s);
    const legL = q(`#${p}-legL`), legR = q(`#${p}-legR`), up = q(`#${p}-upper`);
    const armL = q(`#${p}-armL`), armR = q(`#${p}-armR`);
    gsap.set([legL, legR], { transformOrigin: "50% 0%" });
    gsap.set([armL, armR], { transformOrigin: "50% 8%" });
    for (let i = 0; i < n; i++) {
      const t = from + i * step;
      const a = i % 2 === 0 ? legL : legR;
      const b = i % 2 === 0 ? legR : legL;
      tl.fromTo(a, { scaleY: 1, y: 0 }, { scaleY: 0.86, y: -10, duration: step / 2, ease: "sine.out" }, t);
      tl.to(a, { scaleY: 1, y: 0, duration: step / 2, ease: "sine.in" }, t + step / 2);
      tl.set(b, { scaleY: 1, y: 0 }, t);
      tl.fromTo(up, { y: 0 }, { y: -7, duration: step / 2, ease: "sine.out" }, t);
      tl.to(up, { y: 0, duration: step / 2, ease: "sine.in" }, t + step / 2);
      tl.fromTo(i % 2 === 0 ? armR : armL, { rotation: 0 }, { rotation: i % 2 === 0 ? -5 : 5, duration: step / 2, ease: "sine.out" }, t);
      tl.to(i % 2 === 0 ? armR : armL, { rotation: 0, duration: step / 2, ease: "sine.in" }, t + step / 2);
    }
  }

  window.Manga = { rng, focusLines, rays, rain, speed, boil, hero, walk };
})();
