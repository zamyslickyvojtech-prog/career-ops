// Ukázkové předlohy místo obrázků: generované strojní díly (SVG).
// Používají se, dokud v CONFIG.UKAZKY (index.html) nevyplníš skutečný obrázek v poli `img`.
//
// Použití v HTML:  <div data-ph="flange" data-seed="3"></div>
// Použití v JS:    PH.svg("flange", 3)  → řetězec <svg>…</svg>
// Druhy: shaft-draw, shaft-3d, gear, bracket, flange, frame (svařenec), vise (sestava)
// Barvy bere z CSS proměnných --m1 (světlý kov), --m2, --m3 (tmavý kov), --ln (čáry), --tx (text), --ac (akcent),
// takže se samy přizpůsobí světlému i tmavému režimu.
(() => {
  let uid = 0;
  const rng = seed => { let s = (seed * 7919 + 104729) % 2147483647 || 7; return () => (s = s * 16807 % 2147483647) / 2147483647; };
  const W = 400, H = 260;
  const metal = (id, vertical) => `<linearGradient id="${id}" x1="0" y1="0" x2="${vertical ? 0 : 1}" y2="${vertical ? 1 : 0}"><stop offset="0" stop-color="var(--m3)"/><stop offset=".3" stop-color="var(--m1)"/><stop offset=".55" stop-color="var(--m2)"/><stop offset="1" stop-color="var(--m3)"/></linearGradient>`;
  const shadow = (cx, cy, rx) => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="10" fill="var(--m3)" opacity=".18"/>`;

  function shaft(seed) {
    const r = rng(seed); const n = 3 + Math.floor(r() * 3); const segs = []; let tot = 0;
    for (let i = 0; i < n; i++) { const l = 30 + Math.round(r() * 8) * 10; const d = 30 + Math.round(r() * 6) * 10; segs.push({ l, d }); tot += l; }
    const sc = Math.min(320 / tot, 1.6 / (Math.max(...segs.map(s => s.d)) / 100));
    return { segs, tot, sc, x0: (W - tot * sc) / 2 };
  }

  // Izometrický kvádr: vrací tři viditelné stěny (horní, přední v ose y, boční v ose x).
  // p = projekce bodu (x, y, z) na souřadnice SVG.
  function isoScene(cx, cy, sc) {
    const k = Math.cos(Math.PI / 6), s = .5;
    const p = (x, y, z) => [cx + (x - y) * k * sc, cy + (x + y) * s * sc - z * sc];
    const poly = (pts, f) => `<path d="M${pts.map(q => p(...q).map(v => v.toFixed(1)).join(" ")).join(" L")} Z" fill="${f}" stroke="var(--m3)" stroke-width=".8" stroke-linejoin="round"/>`;
    const box = (x, y, z, dx, dy, dz) => ({
      key: (x + dx / 2) + (y + dy / 2) + (z + dz / 2) * .3,
      svg: poly([[x, y + dy, z], [x + dx, y + dy, z], [x + dx, y + dy, z + dz], [x, y + dy, z + dz]], "var(--m2)") +
        poly([[x + dx, y, z], [x + dx, y + dy, z], [x + dx, y + dy, z + dz], [x + dx, y, z + dz]], "var(--m3)") +
        poly([[x, y, z + dz], [x + dx, y, z + dz], [x + dx, y + dy, z + dz], [x, y + dy, z + dz]], "var(--m1)")
    });
    const draw = boxes => boxes.sort((a, b) => a.key - b.key).map(b => b.svg).join("");
    return { p, box, draw };
  }

  const G = {
    "shaft-draw"(seed) {
      const { segs, tot, sc, x0 } = shaft(seed); const cy = 120; let x = x0, top = "", bot = "", v = "";
      segs.forEach((s, i) => { const h = s.d * sc / 2; top += `${i ? "L" : "M"}${x} ${cy - h} L${x + s.l * sc} ${cy - h} `; bot += `${i ? "L" : "M"}${x} ${cy + h} L${x + s.l * sc} ${cy + h} `; v += `M${x} ${cy - h} V${cy + h} `; x += s.l * sc; });
      v += `M${x} ${cy - segs.at(-1).d * sc / 2} V${cy + segs.at(-1).d * sc / 2}`;
      const big = segs.reduce((a, b) => b.d > a.d ? b : a); const bi = segs.indexOf(big);
      const bx = x0 + segs.slice(0, bi).reduce((a, s) => a + s.l, 0) * sc + big.l * sc / 2;
      const yd = cy + Math.max(...segs.map(s => s.d)) * sc / 2 + 30;
      return `<g fill="none" stroke="var(--ln)" stroke-width="2"><path d="${top}${bot}${v}"/></g>
        <path d="M${x0 - 14} ${cy} H${x + 14}" stroke="var(--ac)" stroke-width="1" stroke-dasharray="12 4 2 4"/>
        <g stroke="var(--ln)" stroke-width="1" fill="none"><path d="M${x0} ${cy} V${yd + 6} M${x} ${cy} V${yd + 6} M${x0 + 6} ${yd} H${x - 6}"/><path d="M${x0} ${yd} l8 -3 v6 z M${x} ${yd} l-8 -3 v6 z" fill="var(--ln)"/></g>
        <g fill="var(--tx)" font-family="Archivo,Arial Narrow,sans-serif" font-size="16" font-weight="700" text-anchor="middle"><text x="${(x0 + x) / 2}" y="${yd - 6}">${tot}</text><text x="${bx}" y="${cy - big.d * sc / 2 - 8}">Ø${big.d} h6</text></g>`;
    },
    "shaft-3d"(seed) {
      const { segs, sc, x0 } = shaft(seed); const cy = 120, id = "g" + (++uid); let x = x0, out = "";
      segs.forEach(s => { const h = s.d * sc / 2, w = s.l * sc, e = h * 0.28; out += `<path d="M${x} ${cy - h} H${x + w} A${e} ${h} 0 0 1 ${x + w} ${cy + h} H${x} Z" fill="url(#${id})" stroke="var(--m3)" stroke-width=".8"/>`; x += w; });
      const f = segs[0]; const h0 = f.d * sc / 2;
      out += `<ellipse cx="${x0}" cy="${cy}" rx="${h0 * 0.28}" ry="${h0}" fill="var(--m2)" stroke="var(--m3)" stroke-width=".8"/>`;
      return `<defs>${metal(id, true)}</defs>${shadow(W / 2, cy + 95, 150)}${out}`;
    },
    gear(seed) {
      const r = rng(seed), n = 14 + Math.floor(r() * 16), R = 100, Rr = R - 12, cx = W / 2, cy = H / 2, id = "g" + (++uid); let d = "";
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, t = Math.PI / n;
        [[Rr, a - t * .55], [R, a - t * .28], [R, a + t * .28], [Rr, a + t * .55]].forEach(([rr, aa], k) => d += `${i + k ? "L" : "M"}${cx + rr * Math.cos(aa)} ${cy + rr * Math.sin(aa)} `); }
      const circ = (x, y, rr) => `M${x + rr} ${y} A${rr} ${rr} 0 1 0 ${x - rr} ${y} A${rr} ${rr} 0 1 0 ${x + rr} ${y} Z `;
      const holes = 4 + Math.floor(r() * 3); let hs = "";
      for (let i = 0; i < holes; i++) { const a = i / holes * Math.PI * 2 + .3; hs += circ(cx + 55 * Math.cos(a), cy + 55 * Math.sin(a), 10 + r() * 6); }
      hs += circ(cx, cy, 22);
      return `<defs><radialGradient id="${id}" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="var(--m1)"/><stop offset=".6" stop-color="var(--m2)"/><stop offset="1" stop-color="var(--m3)"/></radialGradient></defs>
        ${shadow(cx + 8, cy + 112, 110)}
        <path d="${d}Z ${hs}" fill="url(#${id})" fill-rule="evenodd" stroke="var(--m3)" stroke-width="1.2"/><circle cx="${cx}" cy="${cy}" r="${Rr - 10}" fill="none" stroke="var(--m3)" opacity=".5"/>
        <path d="M${cx - 5} ${cy - 22} V${cy - 28} H${cx + 5} V${cy - 22}" fill="none" stroke="var(--m3)" stroke-width="1.2"/>`;
    },
    bracket(seed) {
      const r = rng(seed), a = 70 + r() * 50, b = 50 + r() * 30, h = 60 + r() * 40, t = 12, k = Math.cos(Math.PI / 6), s = .5, cx = W / 2, cy = 175;
      const p = (x, y, z) => `${(cx + (x - y) * k).toFixed(1)} ${(cy + (x + y) * s - z).toFixed(1)}`;
      const poly = (pts, f) => `<path d="M${pts.map(q => p(...q)).join(" L")} Z" fill="${f}" stroke="var(--m3)" stroke-width="1" stroke-linejoin="round"/>`;
      const x0 = -a / 2, y0 = -b / 2;
      let o = poly([[x0, y0 + b, 0], [x0 + a, y0 + b, 0], [x0 + a, y0 + b, t], [x0, y0 + b, t]], "var(--m2)");
      o += poly([[x0 + a, y0, 0], [x0 + a, y0 + b, 0], [x0 + a, y0 + b, t], [x0 + a, y0, t]], "var(--m3)");
      o += poly([[x0, y0, t], [x0 + a, y0, t], [x0 + a, y0 + b, t], [x0, y0 + b, t]], "var(--m1)");
      o += poly([[x0, y0, t], [x0 + t, y0, t], [x0 + t, y0, t + h], [x0, y0, t + h]], "var(--m2)");
      o += poly([[x0 + t, y0, t], [x0 + t, y0 + b, t], [x0 + t, y0 + b, t + h], [x0 + t, y0, t + h]], "var(--m3)");
      o += poly([[x0, y0, t + h], [x0 + t, y0, t + h], [x0 + t, y0 + b, t + h], [x0, y0 + b, t + h]], "var(--m1)");
      o += poly([[x0, y0 + b, t], [x0 + t, y0 + b, t], [x0 + t, y0 + b, t + h], [x0, y0 + b, t + h]], "var(--m2)");
      [[.55, .3], [.55, .7], [.85, .5]].forEach(([u, w]) => { const [hx, hy] = p(x0 + a * u, y0 + b * w, t).split(" ").map(Number); o += `<ellipse cx="${hx}" cy="${hy}" rx="8" ry="4.6" fill="var(--m3)"/>`; });
      const [ux, uy] = p(x0 + t, y0 + b / 2, t + h * .62).split(" ").map(Number);
      o += `<ellipse cx="${ux}" cy="${uy}" rx="6" ry="10" transform="rotate(-30 ${ux} ${uy})" fill="var(--m1)" stroke="var(--m3)"/>`;
      return `${shadow(cx, cy + 60, 140)}${o}`;
    },
    flange(seed) {
      const r = rng(seed), cx = W / 2, cy = 135, R = 110 + r() * 15, ry = R * .42, th = 18, hr = 40 + r() * 12, hh = 40 + r() * 25, id = "g" + (++uid), n = 4 + 2 * Math.floor(r() * 3);
      let holes = ""; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + Math.PI / n; holes += `<ellipse cx="${cx + R * .78 * Math.cos(a)}" cy="${cy + ry * .78 * Math.sin(a)}" rx="9" ry="3.9" fill="var(--m3)"/>`; }
      return `<defs>${metal(id, false)}</defs>${shadow(cx, cy + th + ry + 14, R + 10)}
        <path d="M${cx - R} ${cy} V${cy + th} A${R} ${ry} 0 0 0 ${cx + R} ${cy + th} V${cy} Z" fill="url(#${id})" stroke="var(--m3)"/>
        <ellipse cx="${cx}" cy="${cy}" rx="${R}" ry="${ry}" fill="var(--m1)" stroke="var(--m3)"/>${holes}
        <path d="M${cx - hr} ${cy - hh} V${cy} A${hr} ${hr * .42} 0 0 0 ${cx + hr} ${cy} V${cy - hh} Z" fill="url(#${id})" stroke="var(--m3)"/>
        <ellipse cx="${cx}" cy="${cy - hh}" rx="${hr}" ry="${hr * .42}" fill="var(--m1)" stroke="var(--m3)"/>
        <ellipse cx="${cx}" cy="${cy - hh}" rx="${hr * .6}" ry="${hr * .25}" fill="var(--m3)"/>`;
    },
    // Svařovaný rám z jeklů (podstavec pod stroj): nohy, horní rám, výztuhy, patky.
    frame(seed) {
      const r = rng(seed), L = 520 + Math.round(r() * 4) * 40, B = 340 + Math.round(r() * 3) * 30, Hh = 520 + Math.round(r() * 5) * 40, t = 40, low = 150;
      const k = Math.cos(Math.PI / 6), sc = Math.min(330 / ((L + B) * k), 215 / ((L + B) * .5 + Hh));
      const top = (H - ((L + B) * .5 + Hh) * sc) / 2 + Hh * sc + 4;
      const { box, draw } = isoScene(W / 2 - (L - B) * k * sc / 2, top, sc);
      const bx = [];
      [[0, 0], [L - t, 0], [0, B - t], [L - t, B - t]].forEach(([x, y]) => { bx.push(box(x - 10, y - 10, -8, t + 20, t + 20, 8)); bx.push(box(x, y, 0, t, t, Hh)); });
      [Hh - t, low].forEach(z => {
        const tt = z === low ? 30 : t, o = (t - tt) / 2;
        bx.push(box(t, o, z, L - 2 * t, tt, tt), box(t, B - t + o, z, L - 2 * t, tt, tt));
        bx.push(box(o, t, z, tt, B - 2 * t, tt), box(L - t + o, t, z, tt, B - 2 * t, tt));
      });
      return `${shadow(W / 2, top + (L + B) * .25 * sc + 4, 150)}${draw(bx)}`;
    },
    // Malý strojní svěrák: základová deska, pevná a pohyblivá čelist, šroub s klikou.
    vise(seed) {
      const r = rng(seed), gap = 30 + Math.round(r() * 4) * 8, L = 160, B = 80;
      const { p, box, draw } = isoScene(195, 100, 1.1);
      const xm = L - 28 - gap - 26, id = "g" + (++uid);
      const base = draw([box(0, 0, 0, L, B, 15)]);
      const jaws = draw([box(L - 28, 0, 15, 28, B, 42), box(xm, 4, 15, 26, B - 8, 36), box(L - 34, 6, 30, 6, B - 12, 24), box(xm + 26, 6, 26, 6, B - 12, 22)]);
      const a = p(-70, B / 2, 32), b = p(xm + 4, B / 2, 32), h1 = p(-70, B / 2 - 38, 32), h2 = p(-70, B / 2 + 38, 32);
      return `<defs>${metal(id, true)}</defs>${shadow(W / 2, 238, 150)}${base}
        <path d="M${a[0]} ${a[1]} L${b[0]} ${b[1]}" stroke="var(--m3)" stroke-width="12" stroke-linecap="round"/>
        <path d="M${a[0]} ${a[1]} L${b[0]} ${b[1]}" stroke="var(--m1)" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 4"/>
        <path d="M${h1[0]} ${h1[1]} L${h2[0]} ${h2[1]}" stroke="var(--m2)" stroke-width="7" stroke-linecap="round"/>${jaws}`;
    }
  };

  const svg = (kind, seed) => `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false" style="width:100%;height:100%;display:block">${(G[kind] || G.gear)(seed)}</svg>`;
  const fill = (root = document) => root.querySelectorAll("[data-ph]").forEach(el => { el.innerHTML = svg(el.dataset.ph, +el.dataset.seed || 1); });
  window.PH = { svg, fill, kinds: Object.keys(G) };
  if (document.readyState !== "loading") fill(); else document.addEventListener("DOMContentLoaded", () => fill());
})();
