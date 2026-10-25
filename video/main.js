// Animasi infografik Zakat Emas.
// Semua animasi dikira secara deterministik daripada masa t (saat) melalui render(t),
// supaya setiap bingkai boleh dirakam tepat oleh scripts/render.js.
(() => {
  const TL = window.TIMELINE;
  const DURATION = 60;
  const $ = (id) => document.getElementById(id);

  // ---------- utiliti ----------
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, k) => a + (b - a) * k;
  const ease = {
    out: (x) => 1 - Math.pow(1 - x, 3),
    inOut: (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
    back: (x) => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); },
    bounce: (x) => {
      const n = 7.5625, d = 2.75;
      if (x < 1 / d) return n * x * x;
      if (x < 2 / d) return n * (x -= 1.5 / d) * x + 0.75;
      if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + 0.9375;
      return n * (x -= 2.625 / d) * x + 0.984375;
    },
  };
  const prog = (t, at, dur = 0.6) => clamp((t - at) / dur);
  const fmt = (n) => Math.round(n).toLocaleString("en-US");

  // Masa sesuatu perkataan diucapkan (kejadian ke-n) dalam scene s.
  function W(s, prefix, n = 1) {
    let c = 0;
    for (const w of TL[s - 1].words) {
      if (w.w.toLowerCase().replace(/[^a-z0-9]/g, "").startsWith(prefix) && ++c === n) return w.t;
    }
    throw new Error(`Perkataan "${prefix}" (#${n}) tiada dalam scene ${s}`);
  }

  function set(el, { o = 1, x = 0, y = 0, s = 1, r = 0, base = "" } = {}) {
    el.style.opacity = o;
    el.style.transform = `${base} translate(${x}px, ${y}px) scale(${s}) rotate(${r}deg)`;
  }

  // Animasi masuk standard.
  function enter(el, t, at, kind = "up", dur = 0.7, extra = {}) {
    const p = prog(t, at, dur);
    const e = ease.out(p);
    const st = { o: e, ...extra };
    if (kind === "up") st.y = (1 - e) * 46;
    else if (kind === "left") st.x = -(1 - e) * 80;
    else if (kind === "right") st.x = (1 - e) * 80;
    else if (kind === "pop") { st.s = p <= 0 ? 0.6 : lerp(0.6, 1, ease.back(p)); st.o = clamp(p * 2.5); }
    else if (kind === "fade") st.o = e;
    set(el, st);
    return p;
  }

  // Penjana nombor rawak berbiji (supaya zarah sama setiap kali dirender).
  function rng(seed) {
    return () => {
      seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
      let r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    };
  }

  // ---------- binaan DOM sekali ----------
  const rand = rng(1447);
  const particles = [];
  for (let i = 0; i < 38; i++) {
    const el = document.createElement("div");
    el.className = "pt";
    const size = 4 + rand() * 12;
    el.style.width = el.style.height = `${size}px`;
    $("particles").appendChild(el);
    particles.push({ el, x: rand() * 1920, y: rand() * 1180, v: 8 + rand() * 26, ph: rand() * 6.28, sw: 10 + rand() * 30 });
  }

  const segs = TL.map((sc) => {
    const seg = document.createElement("div");
    seg.className = "seg";
    seg.style.flex = `${sc.end - sc.start}`;
    seg.innerHTML = `<label>${sc.title}</label><div class="track"><div class="fill"></div></div>`;
    $("progress").appendChild(seg);
    return { seg, fill: seg.querySelector(".fill"), sc };
  });

  const months = [];
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2 - Math.PI / 2;
    const c = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    c.setAttribute("cx", 60 + Math.cos(a) * 52);
    c.setAttribute("cy", 60 + Math.sin(a) * 52);
    c.setAttribute("r", 5.5);
    $("s3-months").appendChild(c);
    months.push(c);
  }
  for (let i = 0; i < 24; i++) {
    const a = (i / 24) * Math.PI * 2;
    const l = document.createElementNS("http://www.w3.org/2000/svg", "line");
    l.setAttribute("x1", 250 + Math.cos(a) * 238); l.setAttribute("y1", 250 + Math.sin(a) * 238);
    l.setAttribute("x2", 250 + Math.cos(a) * (i % 2 ? 246 : 254)); l.setAttribute("y2", 250 + Math.sin(a) * (i % 2 ? 246 : 254));
    l.setAttribute("stroke", "#F2C94C"); l.setAttribute("stroke-width", 3); l.setAttribute("opacity", 0.5);
    $("s3-ticks").appendChild(l);
  }

  const coinRand = rng(77);
  const coins = [];
  for (let i = 0; i < 9; i++) {
    $("s4-coins").insertAdjacentHTML("beforeend", '<svg viewBox="0 0 100 100"><use href="#coin"/></svg>');
    coins.push({
      el: $("s4-coins").lastElementChild,
      vx: (coinRand() - 0.5) * 900, vy: -500 - coinRand() * 450, rot: (coinRand() - 0.5) * 720,
      delay: coinRand() * 0.25, s: 0.6 + coinRand() * 0.6,
    });
  }

  $("s5-orn1").innerHTML = `<svg viewBox="0 0 120 120"><g fill="none" stroke="#F2C94C" stroke-width="4">
    <rect x="30" y="30" width="60" height="60"/><rect x="30" y="30" width="60" height="60" transform="rotate(45 60 60)"/>
    <circle cx="60" cy="60" r="14" fill="#F2C94C"/></g></svg>`;

  // Sari kata: pecahkan setiap scene kepada klausa (titik/koma), gabungkan klausa
  // yang terlalu pendek, kemudian bahagi sama rata klausa yang melebihi 8 perkataan.
  const MAX_WORDS = 8;
  const chunks = [];
  TL.forEach((sc, si) => {
    const clauses = [];
    let cur = [];
    sc.words.forEach((w, i) => {
      cur.push(w);
      if (/[.?!,]$/.test(w.w) || i === sc.words.length - 1) { clauses.push(cur); cur = []; }
    });
    for (let i = 0; i < clauses.length - 1; i++) {
      if (clauses[i].length < 3) { clauses[i + 1] = clauses[i].concat(clauses[i + 1]); clauses.splice(i--, 1); }
    }
    for (const c of clauses) {
      const k = Math.ceil(c.length / MAX_WORDS);
      const size = Math.ceil(c.length / k);
      for (let j = 0; j < c.length; j += size) chunks.push({ scene: si, words: c.slice(j, j + size) });
    }
  });
  chunks.forEach((c, i) => {
    c.t0 = c.words[0].t - 0.15;
    const lastW = c.words[c.words.length - 1];
    const next = chunks[i + 1];
    c.t1 = Math.min(lastW.t + lastW.d + 0.7, next ? next.words[0].t - 0.15 : Infinity, TL[c.scene].end - 0.1);
  });
  let shownChunk = null;
  let capSpans = [];

  // ---------- render ----------
  const sceneEls = TL.map((_, i) => $(`s${i + 1}`));

  function render(t) {
    // Latar
    $("pattern").style.transform = `translate(${-t * 5}px, ${-t * 2.5}px)`;
    for (const p of particles) {
      const y = ((p.y - p.v * t) % 1180 + 1180) % 1180 - 60;
      const x = p.x + Math.sin(t * 0.6 + p.ph) * p.sw;
      p.el.style.transform = `translate(${x}px, ${y}px)`;
      p.el.style.opacity = 0.15 + 0.45 * Math.pow(Math.sin(t * 1.2 + p.ph), 2);
    }
    const shimmer = `${50 + 50 * Math.sin(t * 1.1)}% 0`;
    document.querySelectorAll(".goldtext").forEach((el) => (el.style.backgroundPosition = shimmer));
    $("fade").style.opacity = Math.max(1 - prog(t, 0, 0.5), ease.inOut(prog(t, DURATION - 0.7, 0.7)));

    // Bar kemajuan
    segs.forEach(({ seg, fill, sc }) => {
      fill.style.width = `${prog(t, sc.start, sc.end - sc.start) * 100}%`;
      seg.classList.toggle("on", t >= sc.start && t < sc.end);
    });
    set($("topbar"), { o: ease.out(prog(t, 0.2, 0.8)), y: (1 - ease.out(prog(t, 0.2, 0.8))) * -30 });

    // Peralihan scene
    TL.forEach((sc, i) => {
      const a = i === 0 ? 1 : ease.out(prog(t, sc.start - 0.05, 0.55));
      const b = i === TL.length - 1 ? 0 : ease.inOut(prog(t, sc.end - 0.45, 0.45));
      const o = Math.min(a, 1 - b);
      const el = sceneEls[i];
      el.style.display = o <= 0.001 ? "none" : "block";
      set(el, { o, s: lerp(0.97, 1, a) + b * 0.04 });
    });

    if (t < TL[0].end) scene1(t);
    else if (t < TL[1].end) scene2(t);
    else if (t < TL[2].end) scene3(t);
    else if (t < TL[3].end) scene4(t);
    else scene5(t);
    // Scene yang sedang keluar masih dilukis supaya peralihan lancar.
    if (t >= TL[0].end - 0.5 && t < TL[0].end) scene2(t);
    if (t >= TL[1].end - 0.5 && t < TL[1].end) scene3(t);
    if (t >= TL[2].end - 0.5 && t < TL[2].end) scene4(t);
    if (t >= TL[3].end - 0.5 && t < TL[3].end) scene5(t);

    captions(t);
  }

  function scene1(t) {
    enter($("s1-ask"), t, W(1, "tahukah") - 0.15, "pop", 0.6);
    const qp = enter($("s1-q"), t, W(1, "anda") + 0.05, "pop", 0.6,
      { y: Math.sin(t * 2.2) * 10, r: Math.sin(t * 1.6) * 8 });
    if (qp < 1) $("s1-q").style.opacity = clamp(qp * 2.5);
    $("s1-glow").style.opacity = 0.35 + 0.45 * ease.out(prog(t, W(1, "emas"), 1)) + 0.1 * Math.sin(t * 2);

    const tb = W(1, "emas") - 0.25;
    ["s1-b1", "s1-b2", "s1-b3"].forEach((id, i) => {
      const p = prog(t, tb + i * 0.28, 0.75);
      set($(id), { o: clamp(p * 4), y: (1 - ease.bounce(p)) * -340 });
    });
    const sp = ease.inOut(prog(t, W(1, "zakat") + 0.1, 1.1));
    $("s1-shine").style.transform = `translateX(${lerp(-60, 760, sp)}px) skewX(-20deg)`;

    enter($("s1-title"), t, W(1, "mewajibkan") - 0.1, "up", 0.8);
    const lp = ease.out(prog(t, W(1, "mewajibkan") + 0.3, 0.8));
    set($("s1-line"), { o: lp, s: 1 });
    $("s1-line").style.transform = `scaleX(${lp})`;
    enter($("s1-sub"), t, W(1, "mengeluarkan"), "up", 0.7);
    enter($("s1-note"), t, W(1, "zakat") + 0.55, "up", 0.7);
  }

  function scene2(t) {
    enter($("s2").querySelector(".shead"), t, TL[1].start + 0.15, "left", 0.7);
    enter($("s2-f1"), t, W(2, "jenis") - 0.1, "up");
    enter($("s2-f2"), t, W(2, "jumlah") - 0.1, "up");
    enter($("s2-f3"), t, W(2, "syarat") - 0.1, "up");
    enter($("s2-c1"), t, W(2, "simpanan") - 0.35, "left", 0.8);
    enter($("s2-c2"), t, W(2, "perhiasan") - 0.35, "right", 0.8);
    enter($("s2-neq"), t, W(2, "mempunyai"), "pop", 0.6, { r: 0 });
    enter($("s2-banner"), t, W(2, "berbeza") - 0.25, "up", 0.6, { base: "translateX(-50%)" });
    // Kad yang sedang disebut diserlahkan.
    const hl = (el, a, b) => (el.style.borderColor = t >= a && t < b ? "rgba(242,201,76,.95)" : "");
    hl($("s2-f1"), W(2, "jenis"), W(2, "jumlah"));
    hl($("s2-f2"), W(2, "jumlah"), W(2, "syarat"));
    hl($("s2-f3"), W(2, "syarat"), W(2, "simpanan") - 0.4);
    hl($("s2-c1"), W(2, "simpanan") - 0.3, W(2, "perhiasan") - 0.3);
    hl($("s2-c2"), W(2, "perhiasan") - 0.3, W(2, "mempunyai"));
  }

  function scene3(t) {
    enter($("s3").querySelector(".shead"), t, TL[2].start + 0.15, "left", 0.7);
    enter($("s3-left"), t, W(3, "bagi"), "pop", 0.8);
    const cp = ease.inOut(prog(t, W(3, "nisab") + 0.1, W(3, "85") + 0.7 - W(3, "nisab")));
    $("s3-ring").style.strokeDashoffset = 1256.6 * (1 - cp);
    $("s3-num").textContent = Math.round(85 * cp);
    const pulse = prog(t, W(3, "85") + 0.8, 0.8);
    $("s3-ring").style.filter = pulse > 0 && pulse < 1 ? `drop-shadow(0 0 ${30 * Math.sin(pulse * Math.PI)}px #F2C94C)` : "";

    enter($("s3-c1"), t, W(3, "apabila") - 0.1, "right", 0.7);
    $("s3-t1").style.strokeDashoffset = 90 * (1 - ease.out(prog(t, W(3, "nisab", 2), 0.5)));
    enter($("s3-plus"), t, W(3, "dan") - 0.1, "pop", 0.5);
    enter($("s3-c2"), t, W(3, "haul") - 0.15, "right", 0.7);
    const mp = prog(t, W(3, "iaitu"), W(3, "hijrah") + 0.3 - W(3, "iaitu"));
    months.forEach((c, i) => c.setAttribute("fill", i < Math.round(mp * 12) ? "#F2C94C" : "rgba(255,255,255,.18)"));
    $("s3-t2").style.strokeDashoffset = 90 * (1 - ease.out(prog(t, W(3, "hijrah") + 0.2, 0.5)));

    const sp = prog(t, W(3, "wajib") - 0.25, 0.45);
    set($("s3-stamp"), { o: clamp(sp * 3), s: lerp(2.2, 1, ease.out(sp)), r: -5 });
    enter($("s3-foot"), t, W(3, "tertakluk") - 0.1, "fade", 0.6);
  }

  function scene4(t) {
    enter($("s4").querySelector(".shead"), t, TL[3].start + 0.15, "left", 0.7);
    enter($("s4-left"), t, W(4, "kadar") - 0.1, "pop", 0.8);
    const rp = ease.inOut(prog(t, W(4, "dua"), W(4, "peratus") + 0.4 - W(4, "dua")));
    $("s4-rate").textContent = (2.5 * rp).toFixed(1);
    $("s4-slice").setAttribute("stroke-dasharray", `${1193.8 * 0.025 * rp} 1193.8`);
    const glow = prog(t, W(4, "peratus") + 0.4, 1.0);
    $("s4-slice").style.filter = glow > 0 && glow < 1 ? `drop-shadow(0 0 ${24 * Math.sin(glow * Math.PI)}px #FFE9A3)` : "";

    enter($("s4-calc"), t, W(4, "contohnya") - 0.3, "right", 0.8);
    enter($("s4-r1"), t, W(4, "nilai") - 0.1, "up", 0.6);
    const vp = ease.out(prog(t, W(4, "nilai"), W(4, "ringgit") + 0.2 - W(4, "nilai")));
    $("s4-val").textContent = fmt(10000 * vp);
    enter($("s4-r2"), t, W(4, "ringgit") + 0.3, "up", 0.6);
    $("s4-sep").style.transform = `scaleX(${ease.out(prog(t, W(4, "zakatnya") - 0.3, 0.6))})`;
    enter($("s4-r3"), t, W(4, "zakatnya") - 0.1, "up", 0.6);
    const zp = ease.out(prog(t, W(4, "zakatnya") + 0.2, W(4, "ringgit", 2) + 0.3 - W(4, "zakatnya")));
    $("s4-zak").textContent = fmt(250 * zp);
    enter($("s4-form"), t, W(4, "ringgit", 2) + 0.6, "up", 0.6);

    const tc = W(4, "ringgit", 2) + 0.25;
    coins.forEach((c) => {
      const dt = t - tc - c.delay;
      if (dt <= 0 || dt > 2.2) { c.el.style.opacity = 0; return; }
      const x = 1560 + c.vx * dt;
      const y = 640 + c.vy * dt + 0.5 * 1500 * dt * dt;
      c.el.style.opacity = clamp(dt * 8) * (1 - clamp((dt - 1.6) / 0.6));
      c.el.style.transform = `translate(${x}px, ${y}px) rotate(${c.rot * dt}deg) scale(${c.s})`;
    });
  }

  function scene5(t) {
    const tB = W(5, "sempurnakan") - 0.6;
    const out = ease.inOut(prog(t, tB, 0.5));
    set($("s5a"), { o: 1 - out, y: -40 * out });
    $("s5a").style.display = out >= 1 ? "none" : "block";
    enter($("s5a").querySelector(".shead"), t, TL[4].start + 0.15, "left", 0.7);
    [["s5-a1", "semak", 0], ["s5-a2", "tunaikan", 0.25]].forEach(([id, w, d]) => {
      const el = $(id);
      const p = enter(el, t, TL[4].start + 0.6 + d, "up", 0.7);
      const on = ease.out(prog(t, W(5, w) - 0.15, 0.4));
      el.style.opacity = p * lerp(0.35, 1, on);
      el.style.borderColor = on > 0.5 ? "rgba(242,201,76,.95)" : "";
      el.querySelector(".aico").style.background = `rgba(242,201,76,${lerp(0.08, 0.25, on)})`;
    });

    const bp = prog(t, tB + 0.3, 0.3);
    $("s5b").style.display = bp <= 0 ? "none" : "block";
    enter($("s5-orn1"), t, tB + 0.3, "pop", 0.8, { r: (t - tB) * 20 });
    enter($("s5-l1"), t, W(5, "sempurnakan") - 0.1, "up", 0.8);
    enter($("s5-l2"), t, W(5, "sucikan") - 0.1, "up", 0.8);
    const lp = ease.out(prog(t, W(5, "harta") + 0.2, 0.8));
    $("s5-line").style.opacity = lp;
    $("s5-line").style.transform = `scaleX(${lp})`;
    enter($("s5-doa"), t, W(5, "semoga") - 0.1, "up", 0.9);
  }

  function captions(t) {
    const c = chunks.find((ch) => t >= ch.t0 && t < ch.t1) || null;
    const box = $("capline");
    if (c !== shownChunk) {
      shownChunk = c;
      box.innerHTML = "";
      capSpans = [];
      if (c) c.words.forEach((w, i) => {
        const sp = document.createElement("span");
        sp.className = "w";
        sp.textContent = w.w;
        box.appendChild(sp);
        if (i < c.words.length - 1) box.appendChild(document.createTextNode(" "));
        capSpans.push([sp, w]);
      });
    }
    if (!c) { box.style.opacity = 0; return; }
    box.style.opacity = Math.min(prog(t, c.t0, 0.15), 1 - prog(t, c.t1 - 0.15, 0.15));
    for (const [sp, w] of capSpans) {
      sp.classList.toggle("said", t >= w.t);
      sp.classList.toggle("now", t >= w.t && t < w.t + Math.max(w.d, 0.25));
    }
  }

  window.DURATION = DURATION;
  window.renderFrame = render;
  window.ready = document.fonts.ready.then(() => true);

  // Pratonton dalam pelayar: buka index.html (tambah ?t=12 untuk lompat ke saat tertentu).
  const q = new URLSearchParams(location.search);
  if (q.has("t")) render(parseFloat(q.get("t")));
  else if (!q.has("render")) {
    const audio = new Audio("../output/zakat-emas-audio.m4a");
    const t0 = performance.now();
    audio.play().catch(() => {});
    const loop = () => {
      const t = audio.currentTime > 0 ? audio.currentTime : (performance.now() - t0) / 1000;
      render(t % DURATION);
      requestAnimationFrame(loop);
    };
    loop();
  } else render(0);
})();
