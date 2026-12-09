/* ---------- QR code (mode octet, correction M, versions 1 à 10) ---------- */
function qrMatrix(text) {
  const data = Array.from(new TextEncoder().encode(text));
  const VER = [null, [10, [1, 16]], [16, [1, 28]], [26, [1, 44]], [18, [2, 32]], [24, [2, 43]], [16, [4, 27]], [18, [4, 31]], [22, [2, 38], [2, 39]], [22, [3, 36], [2, 37]], [26, [4, 43], [1, 44]]];
  const ALIGN = [null, [], [6, 18], [6, 22], [6, 26], [6, 30], [6, 34], [6, 22, 38], [6, 24, 42], [6, 26, 46], [6, 28, 50]];
  let v = 0, ecLen = 0, groups = null, cap = 0;
  for (let i = 1; i <= 10 && !v; i++) {
    const c = VER[i].slice(1).reduce((s, g) => s + g[0] * g[1], 0);
    if (4 + (i < 10 ? 8 : 16) + data.length * 8 <= c * 8) { v = i; ecLen = VER[i][0]; groups = VER[i].slice(1); cap = c; }
  }
  if (!v) return null;
  const bits = [];
  const push = (val, len) => { for (let i = len - 1; i >= 0; i--) bits.push((val >> i) & 1); };
  push(4, 4); push(data.length, v < 10 ? 8 : 16); data.forEach(b => push(b, 8));
  for (let i = 0; i < 4 && bits.length < cap * 8; i++) bits.push(0);
  while (bits.length % 8) bits.push(0);
  const cw = [];
  for (let i = 0; i < bits.length; i += 8) cw.push(bits.slice(i, i + 8).reduce((a, b) => a << 1 | b, 0));
  for (let k = 0; cw.length < cap; k++) cw.push(k % 2 ? 17 : 236);
  // Reed-Solomon sur GF(256)
  const EXP = [], LOG = [];
  for (let i = 0, x = 1; i < 255; i++) { EXP[i] = x; LOG[x] = i; x <<= 1; if (x & 256) x ^= 0x11d; }
  for (let i = 255; i < 512; i++) EXP[i] = EXP[i - 255];
  const mul = (a, b) => a && b ? EXP[LOG[a] + LOG[b]] : 0;
  let gen = [1];
  for (let i = 0; i < ecLen; i++) {
    const nx = new Array(gen.length + 1).fill(0);
    gen.forEach((c, j) => { nx[j] ^= c; nx[j + 1] ^= mul(c, EXP[i]); });
    gen = nx;
  }
  const rs = block => {
    const r = new Array(ecLen).fill(0);
    block.forEach(b => { const f = b ^ r.shift(); r.push(0); if (f) for (let j = 0; j < ecLen; j++) r[j] ^= mul(gen[j + 1], f); });
    return r;
  };
  const dB = [], eB = [];
  let pos = 0;
  groups.forEach(([cnt, len]) => { for (let i = 0; i < cnt; i++) { const b = cw.slice(pos, pos + len); pos += len; dB.push(b); eB.push(rs(b)); } });
  const out = [];
  for (let i = 0; i < Math.max(...dB.map(b => b.length)); i++) dB.forEach(b => { if (i < b.length) out.push(b[i]); });
  for (let i = 0; i < ecLen; i++) eB.forEach(b => out.push(b[i]));
  // matrice
  const n = 17 + 4 * v;
  const M = Array.from({ length: n }, () => new Array(n).fill(0));
  const F = Array.from({ length: n }, () => new Array(n).fill(false));
  const set = (r, c, on) => { M[r][c] = on ? 1 : 0; F[r][c] = true; };
  const finder = (r0, c0) => {
    for (let dr = -1; dr <= 7; dr++) for (let dc = -1; dc <= 7; dc++) {
      const r = r0 + dr, c = c0 + dc;
      if (r < 0 || c < 0 || r >= n || c >= n) continue;
      const inside = dr >= 0 && dr <= 6 && dc >= 0 && dc <= 6;
      set(r, c, inside && (dr === 0 || dr === 6 || dc === 0 || dc === 6 || (dr >= 2 && dr <= 4 && dc >= 2 && dc <= 4)));
    }
  };
  finder(0, 0); finder(0, n - 7); finder(n - 7, 0);
  const al = ALIGN[v];
  al.forEach(r => al.forEach(c => {
    if ((r === 6 && c === 6) || (r === 6 && c === n - 7) || (r === n - 7 && c === 6)) return;
    for (let dr = -2; dr <= 2; dr++) for (let dc = -2; dc <= 2; dc++) set(r + dr, c + dc, Math.max(Math.abs(dr), Math.abs(dc)) !== 1);
  }));
  for (let i = 8; i < n - 8; i++) { if (!F[6][i]) set(6, i, i % 2 === 0); if (!F[i][6]) set(i, 6, i % 2 === 0); }
  set(n - 8, 8, 1);
  for (let i = 0; i < 9; i++) { if (!F[8][i]) set(8, i, 0); if (!F[i][8]) set(i, 8, 0); }
  for (let i = 0; i < 8; i++) { if (!F[8][n - 1 - i]) set(8, n - 1 - i, 0); if (!F[n - 1 - i][8]) set(n - 1 - i, 8, 0); }
  if (v >= 7) {
    let rem = v;
    for (let i = 0; i < 12; i++) rem = (rem << 1) ^ ((rem >> 11) * 0x1f25);
    const vb = v << 12 | rem;
    for (let i = 0; i < 18; i++) { const a = n - 11 + i % 3, b = Math.floor(i / 3), on = (vb >> i) & 1; set(a, b, on); set(b, a, on); }
  }
  let bi = 0;
  for (let right = n - 1; right >= 1; right -= 2) {
    if (right === 6) right = 5;
    for (let vert = 0; vert < n; vert++) for (let j = 0; j < 2; j++) {
      const c = right - j, r = ((right + 1) & 2) === 0 ? n - 1 - vert : vert;
      if (F[r][c]) continue;
      M[r][c] = bi < out.length * 8 ? (out[bi >> 3] >> (7 - (bi & 7))) & 1 : 0;
      bi++;
    }
  }
  const MASKS = [(r, c) => (r + c) % 2 === 0, (r, c) => r % 2 === 0, (r, c) => c % 3 === 0, (r, c) => (r + c) % 3 === 0,
    (r, c) => (Math.floor(r / 2) + Math.floor(c / 3)) % 2 === 0, (r, c) => (r * c) % 2 + (r * c) % 3 === 0,
    (r, c) => ((r * c) % 2 + (r * c) % 3) % 2 === 0, (r, c) => ((r + c) % 2 + (r * c) % 3) % 2 === 0];
  const build = k => {
    const m = M.map((row, r) => row.map((x, c) => F[r][c] ? x : x ^ (MASKS[k](r, c) ? 1 : 0)));
    let rem = k;
    for (let i = 0; i < 10; i++) rem = (rem << 1) ^ ((rem >> 9) * 0x537);
    const fb = (k << 10 | rem) ^ 0x5412;
    const bit = i => (fb >> i) & 1;
    for (let i = 0; i <= 5; i++) m[i][8] = bit(i);
    m[7][8] = bit(6); m[8][8] = bit(7); m[8][7] = bit(8);
    for (let i = 9; i < 15; i++) m[8][14 - i] = bit(i);
    for (let i = 0; i < 8; i++) m[8][n - 1 - i] = bit(i);
    for (let i = 8; i < 15; i++) m[n - 15 + i][8] = bit(i);
    return m;
  };
  const penalty = m => {
    let p = 0, dark = 0;
    for (let a = 0; a < n; a++) {
      [m[a], m.map(row => row[a])].forEach(line => {
        let run = 1;
        for (let i = 1; i < n; i++) {
          if (line[i] === line[i - 1]) { run++; if (run === 5) p += 3; else if (run > 5) p++; } else run = 1;
        }
        const s = line.join('');
        for (let i = 0; i + 11 <= n; i++) { const t = s.substr(i, 11); if (t === '10111010000' || t === '00001011101') p += 40; }
      });
    }
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
      dark += m[r][c];
      if (r < n - 1 && c < n - 1 && m[r][c] === m[r][c + 1] && m[r][c] === m[r + 1][c] && m[r][c] === m[r + 1][c + 1]) p += 3;
    }
    return p + Math.max(0, Math.ceil(Math.abs(dark * 20 - n * n * 10) / (n * n)) - 1) * 10;
  };
  let best = null, bestP = Infinity;
  for (let k = 0; k < 8; k++) { const m = build(k), p = penalty(m); if (p < bestP) { bestP = p; best = m; } }
  return best;
}
