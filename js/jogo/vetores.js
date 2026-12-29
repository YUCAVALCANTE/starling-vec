// Starling.vec: a matemática das bancadas, sem tela. Tudo tem semente fixa: a mesma configuração dá sempre o mesmo número,
// em qualquer aparelho. O trabalho é contado em distâncias calculadas, e não em segundos. Roda no navegador e no Node (ferramentas/conferir_bancadas.mjs).
export function sorteio(semente) {
  let a = semente >>> 0, guarda = null;
  const u = () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const g = () => { if (guarda != null) { const x = guarda; guarda = null; return x; } const r = Math.sqrt(-2 * Math.log(1 - u())), f = 2 * Math.PI * u(); guarda = r * Math.sin(f); return r * Math.cos(f); };
  return { u, g };
}
const bandoDe = (n, d) => ({ n, d, X: new Float32Array(n * d) });

// ---------- os bandos ----------
// névoa: cada coluna sorteada por conta própria. folha: duas direções só, dobradas dentro de d colunas, com um pouco de ruído.
function nevoa(n, d, s) { const b = bandoDe(n, d), r = sorteio(s); for (let i = 0; i < n * d; i++) b.X[i] = r.g(); return b; }
function folha(n, d, s, ruido = 0) {
  const b = bandoDe(n, d), forma = sorteio(77), r = sorteio(s), W = Array.from({ length: d }, () => [forma.g(), forma.g(), forma.g() * .8, forma.g() * .8, forma.u() * 6.28]);
  for (let i = 0; i < n; i++) { const p = r.u() * 2 - 1, q = r.u() * 2 - 1; for (let j = 0; j < d; j++) { const w = W[j]; b.X[i * d + j] = w[0] * p + w[1] * q + .35 * Math.sin(w[2] * p * 2 + w[3] * q * 2 + w[4]) + (ruido ? ruido * r.g() : 0); } }
  return b;
}
const guarda = new Map();
const uma = (k, f) => { if (!guarda.has(k)) { if (guarda.size > 40) guarda.delete(guarda.keys().next().value); guarda.set(k, f()); } return guarda.get(k); };

let textos = null; // { n, d, X, antigos }: os vetores reais do glossário (conteudo/textos.json e vetores.bin)
export function porTextos(buf, info) {
  const q = new Int16Array(buf), X = new Float32Array(q.length); for (let i = 0; i < q.length; i++) X[i] = q[i] / 32767 * info.escala;
  const d = info.d, corta = (a, b) => ({ n: b - a, d, X: X.slice(a * d, b * d) });
  textos = { tudo: corta(0, info.n), antigos: corta(0, info.antigos), consultas: corta(info.n, info.n + info.consultas) }; guarda.clear();
}
// para a oficina livre: os mais próximos de um texto do acervo ou de uma das perguntas, em qualquer dos dois idiomas
export function vizinhos(M, i, k = 8, regua = 'cos') { return menores(Array.from({ length: M.textos }, (_, j) => j).filter(j => j !== i).map(j => [REGUA[regua](M.X, i, M.X, j, M.d), j]), k); }
export const temTextos = () => !!textos;
// cada bando vem com consultas que não fazem parte dele; nos textos, são perguntas escritas à mão
export function bando(id, d = 384) {
  if (id === 'textos') return { base: textos.tudo, cons: textos.consultas };
  return uma(`b:${id}:${d}`, () => {
    if (id === 'nevoa') return { base: nevoa(2000, d, 11), cons: nevoa(25, d, 12) };
    if (id === 'folha') return { base: folha(2000, d, 11, 0), cons: folha(25, d, 12, 0) };
    if (id === 'amassada') return { base: folha(2000, d, 11, .12), cons: folha(25, d, 12, .12) };
    throw new Error(id);
  });
}

// ---------- medir ----------
export function l2(A, i, B, j, d) { let s = 0; for (let k = 0, a = i * d, b = j * d; k < d; k++) { const x = A[a + k] - B[b + k]; s += x * x; } return Math.sqrt(s); }
function cosd(A, i, B, j, d) { let s = 0, na = 0, nb = 0; for (let k = 0, a = i * d, b = j * d; k < d; k++) { const x = A[a + k], y = B[b + k]; s += x * y; na += x * x; nb += y * y; } return 1 - s / Math.sqrt(na * nb); }
const REGUA = { l2, cos: cosd };
const menores = (ds, k) => ds.sort((a, b) => a[0] - b[0] || a[1] - b[1]).slice(0, k);
export function exata(b, c, j, k, regua = 'l2') { const f = REGUA[regua], o = []; for (let i = 0; i < b.n; i++) o.push([f(b.X, i, c.X, j, b.d), i]); return menores(o, k); }
const verdade = (chave, B, k, regua) => uma(`v:${chave}:${k}:${regua}`, () => Array.from({ length: B.cons.n }, (_, j) => exata(B.base, B.cons, j, k, regua)));
const acertos = (certo, achou) => { const s = new Set(certo.map(x => x[1])); return achou.filter(x => s.has(x[1])).length / certo.length; };
const media = v => v.reduce((a, b) => a + b, 0) / v.length;
const mediana = v => { const o = [...v].sort((a, b) => a - b), m = o.length >> 1; return o.length % 2 ? o[m] : (o[m - 1] + o[m]) / 2; };

// ---------- referências e desigualdade triangular ----------
function comReferencias(id, d, refs, k, regua) {
  const B = bando(id, d), { base: b, cons: c } = B, f = REGUA[regua], chave = `${id}:${d}`;
  // as referências são sorteadas entre as aves; as distâncias até elas ficam guardadas antes de qualquer consulta
  const T = uma(`p:${chave}:${refs}:${regua}`, () => { const r = sorteio(5), ids = []; while (ids.length < refs) { const i = Math.floor(r.u() * b.n); if (!ids.includes(i)) ids.push(i); } return ids.map(p => Float32Array.from({ length: b.n }, (_, i) => f(b.X, i, b.X, p, b.d))).map((t, z) => [ids[z], t]); });
  const V = verdade(chave, B, k, regua), ac = [], des = [];
  for (let j = 0; j < c.n; j++) {
    const dq = T.map(([p]) => f(b.X, p, c.X, j, b.d)), piso = new Float32Array(b.n);
    for (let i = 0; i < b.n; i++) { let m = 0; for (let z = 0; z < T.length; z++) m = Math.max(m, Math.abs(dq[z] - T[z][1][i])); piso[i] = m; }
    const fila = Array.from(piso.keys()).sort((x, y) => piso[x] - piso[y]); let top = [], med = 0;
    for (const i of fila) { if (top.length === k && piso[i] > top[k - 1][0] + 1e-6) break; med++; top.push([f(b.X, i, c.X, j, b.d), i]); top = menores(top, k); }
    ac.push(acertos(V[j], top)); des.push(1 - med / b.n);
  }
  return { acerto: media(ac), descarte: media(des), trabalho: (1 - media(des)) + refs / b.n };
}

// ---------- regiões ----------
function agrupar(b, g, semente = 3) {
  const { n, d, X } = b, r = sorteio(semente), C = new Float32Array(g * d), dono = new Int32Array(n);
  const ini = []; while (ini.length < g) { const i = Math.floor(r.u() * n); if (!ini.includes(i)) ini.push(i); } ini.forEach((i, z) => C.set(X.subarray(i * d, i * d + d), z * d));
  for (let v = 0; v < 12; v++) {
    for (let i = 0; i < n; i++) dono[i] = maisPerto(X, i, C, g, d);
    const S = new Float32Array(g * d), q = new Int32Array(g); for (let i = 0; i < n; i++) { q[dono[i]]++; for (let k = 0; k < d; k++) S[dono[i] * d + k] += X[i * d + k]; }
    for (let z = 0; z < g; z++) if (q[z]) for (let k = 0; k < d; k++) C[z * d + k] = S[z * d + k] / q[z];
  }
  for (let i = 0; i < n; i++) dono[i] = maisPerto(X, i, C, g, d);
  return { g, C, dono };
}
function maisPerto(X, i, C, g, d) { let m = Infinity, w = 0; for (let z = 0; z < g; z++) { const s = l2(X, i, C, z, d); if (s < m) { m = s; w = z; } } return w; }
function porRegioes(b, G, c, j, k, visitas, vale = null) {
  const ord = menores(Array.from({ length: G.g }, (_, z) => [l2(G.C, z, c.X, j, b.d), z]), visitas).map(x => x[1]), abre = new Set(ord), o = [];
  for (let i = 0; i < b.n; i++) if (abre.has(G.dono[i]) && (!vale || vale(i))) o.push([l2(b.X, i, c.X, j, b.d), i]);
  return { achou: menores([...o], k), medidas: o.length + G.g };
}

// ---------- caminhos: grafo em camadas, na ideia do HNSW, em versão pequena ----------
function grafo(b, M, efC, semente = 9) {
  const { n, d, X } = b, r = sorteio(semente), mL = 1 / Math.log(M), nivel = Array.from({ length: n }, () => Math.min(4, Math.floor(-Math.log(1 - r.u()) * mL))), viz = [[], [], [], [], []];
  let entrada = 0, topo = nivel[0]; for (let l = 0; l <= topo; l++) viz[l][0] = [];
  const cap = l => (l ? M : 2 * M);
  for (let i = 1; i < n; i++) {
    let ep = [entrada];
    for (let l = topo; l > nivel[i]; l--) ep = passeio(b, viz[l], X, i, ep, 1).achou.map(x => x[1]);
    for (let l = Math.min(topo, nivel[i]); l >= 0; l--) {
      const w = passeio(b, viz[l], X, i, ep, efC).achou, esc = variados(b, w, M); viz[l][i] = esc;
      for (const v of esc) { viz[l][v].push(i); if (viz[l][v].length > cap(l)) viz[l][v] = variados(b, menores(viz[l][v].map(y => [l2(X, v, X, y, d), y]), 999), cap(l)); }
      ep = w.map(x => x[1]);
    }
    if (nivel[i] > topo) { for (let l = topo + 1; l <= nivel[i]; l++) viz[l][i] = []; topo = nivel[i]; entrada = i; }
  }
  return { viz, entrada, topo, ligacoes: viz.reduce((s, c) => s + c.reduce((a, v) => a + (v?.length || 0), 0), 0) };
}
// guarda ligações para lados diferentes: uma vizinha que está mais perto de outra já escolhida fica para depois
function variados(b, w, M) { const s = [], resto = []; for (const [x, i] of w) { if (s.length >= M) break; if (s.every(y => l2(b.X, i, b.X, y, b.d) > x)) s.push(i); else resto.push(i); } while (s.length < M && resto.length) s.push(resto.shift()); return s; }
function passeio(b, viz, Q, j, ep, ef) {
  const vis = new Set(ep), cand = ep.map(i => [l2(b.X, i, Q, j, b.d), i]).sort((x, y) => x[0] - y[0]); let achou = cand.slice(0, ef), med = ep.length;
  while (cand.length) {
    const [dc, c] = cand.shift(); if (achou.length >= ef && dc > achou[achou.length - 1][0]) break;
    for (const v of viz[c]) { if (vis.has(v)) continue; vis.add(v); med++; const dv = l2(b.X, v, Q, j, b.d);
      if (achou.length < ef || dv < achou[achou.length - 1][0]) { por(cand, [dv, v]); por(achou, [dv, v]); if (achou.length > ef) achou.pop(); } }
  }
  return { achou, medidas: med };
}
function por(v, x) { let a = 0, b = v.length; while (a < b) { const m = (a + b) >> 1; if (v[m][0] < x[0]) a = m + 1; else b = m; } v.splice(a, 0, x); }
function porCaminhos(b, G, c, j, k, ef) { let ep = [G.entrada], med = 0; for (let l = G.topo; l > 0; l--) { const r = passeio(b, G.viz[l], c.X, j, ep, 1); med += r.medidas; ep = [r.achou[0][1]]; } const r = passeio(b, G.viz[0], c.X, j, ep, Math.max(ef, k)); return { achou: r.achou.slice(0, k), medidas: med + r.medidas }; }

// ---------- sombras: menos colunas ----------
export function componentes(b, m) { // direções de maior variação, por iteração em bloco
  const { n, d, X } = b, mu = new Float64Array(d); for (let i = 0; i < n; i++) for (let k = 0; k < d; k++) mu[k] += X[i * d + k] / n;
  const S = new Float64Array(d * d); for (let i = 0; i < n; i++) for (let a = 0; a < d; a++) { const x = X[i * d + a] - mu[a]; for (let c = a; c < d; c++) S[a * d + c] += x * (X[i * d + c] - mu[c]) / n; }
  for (let a = 0; a < d; a++) for (let c = 0; c < a; c++) S[a * d + c] = S[c * d + a];
  const r = sorteio(21); let V = Array.from({ length: m }, () => Float64Array.from({ length: d }, () => r.g()));
  const orto = () => { for (let a = 0; a < m; a++) { for (let c = 0; c < a; c++) { let s = 0; for (let k = 0; k < d; k++) s += V[a][k] * V[c][k]; for (let k = 0; k < d; k++) V[a][k] -= s * V[c][k]; } let q = 0; for (let k = 0; k < d; k++) q += V[a][k] ** 2; q = Math.sqrt(q) || 1; for (let k = 0; k < d; k++) V[a][k] /= q; } };
  orto(); for (let t = 0; t < 14; t++) { V = V.map(v => { const o = new Float64Array(d); for (let a = 0; a < d; a++) { let s = 0; for (let k = 0; k < d; k++) s += S[a * d + k] * v[k]; o[a] = s; } return o; }); orto(); }
  return V;
}
function projetar(b, V) { const m = V.length, o = bandoDe(b.n, m); for (let i = 0; i < b.n; i++) for (let a = 0; a < m; a++) { let s = 0; for (let k = 0; k < b.d; k++) s += b.X[i * b.d + k] * V[a][k]; o.X[i * m + a] = s; } return o; }
export function direcoes(metodo, b, m) {
  if (metodo === 'pca') return uma(`pca:${b.n}:${b.d}`, () => componentes(b, Math.min(b.d, 128))).slice(0, m);
  if (metodo === 'colunas') return Array.from({ length: m }, (_, a) => { const v = new Float64Array(b.d); v[a] = 1; return v; });
  const r = sorteio(31); return Array.from({ length: m }, () => Float64Array.from({ length: b.d }, () => r.g() / Math.sqrt(m)));
}

// ---------- tinta rala: menos bits por número ----------
function codificar(b, bits) {
  const { n, d, X } = b, o = new Float32Array(n * d); if (bits === 32) return { q: v => v, X };
  if (bits === 1) { for (let i = 0; i < n * d; i++) o[i] = X[i] >= 0 ? 1 : -1; return { X: o, q: v => v.map(x => (x >= 0 ? 1 : -1)) }; }
  const ni = 2 ** bits - 1, lo = new Float32Array(d).fill(Infinity), hi = new Float32Array(d).fill(-Infinity);
  for (let i = 0; i < n; i++) for (let k = 0; k < d; k++) { lo[k] = Math.min(lo[k], X[i * d + k]); hi[k] = Math.max(hi[k], X[i * d + k]); }
  for (let i = 0; i < n; i++) for (let k = 0; k < d; k++) { const p = (hi[k] - lo[k]) / ni || 1; o[i * d + k] = lo[k] + Math.round((X[i * d + k] - lo[k]) / p) * p; }
  return { X: o, q: v => v };
}

// ---------- quantas direções: estimativa pelas duas vizinhas mais próximas (TwoNN) ----------
export function duasVizinhas(b, ids) {
  const L = []; for (const i of ids) { let a = Infinity, c = Infinity; for (const j of ids) if (j !== i) { const s = l2(b.X, i, b.X, j, b.d); if (s < 1e-9) continue; if (s < a) { c = a; a = s; } else if (s < c) c = s; } if (a > 0 && c > a) L.push(Math.log(c / a)); }
  L.sort((x, y) => x - y); const m = Math.floor(L.length * .9); let sx = 0, sy = 0; for (let i = 0; i < m; i++) { const y = -Math.log(1 - (i + 1) / L.length); sx += L[i] * L[i]; sy += L[i] * y; } return sy / sx;
}

// ---------- os experimentos ----------
const K = 10;
const LAB = {
  // de poucas a muitas colunas: como as distâncias se espalham
  nevoa({ d, forma }) {
    const B = bando(forma, d), raz = [], esp = [], hist = new Array(24).fill(0);
    for (let j = 0; j < B.cons.n; j++) { const ds = exata(B.base, B.cons, j, B.base.n).map(x => x[0]), m = ds[ds.length >> 1]; raz.push(ds[0] / m); esp.push(ds[Math.floor(ds.length * .95)] / m - ds[Math.floor(ds.length * .05)] / m); for (const x of ds) hist[Math.min(23, Math.floor(x / m * 12))]++; }
    return { razao: mediana(raz), espalha: media(esp), hist };
  },
  pivos({ base, d = 384, refs, regua = 'l2' }) { return comReferencias(base, d, refs, K, regua); },
  folha({ base, n = 600 }) {
    const b = base === 'textos' ? textos.antigos : bando(base, 384).base, est = [];
    for (let v = 0; v < 8; v++) { const r = sorteio(100 + v), ids = Array.from({ length: b.n }, (_, i) => i); for (let i = 0; i < Math.min(n, b.n); i++) { const j = i + Math.floor(r.u() * (b.n - i)); [ids[i], ids[j]] = [ids[j], ids[i]]; } est.push(duasVizinhas(b, ids.slice(0, n))); }
    est.sort((a, c) => a - c); return { dim: mediana(est), de: est[0], ate: est[7], faixa: est[7] - est[0] };
  },
  sombra({ metodo, m, base = 'textos' }) {
    const B = bando(base), V = direcoes(metodo, B.base, m), b = projetar(B.base, V), c = projetar(B.cons, V), T = verdade(`${base}:384`, B, K, 'l2');
    return { acerto: media(T.map((t, j) => acertos(t, exata(b, c, j, K)))), memoria: m / 384 };
  },
  regioes({ grupos, visitas, base = 'textos', d = 384 }) {
    const B = bando(base, d), G = uma(`g:${base}:${d}:${grupos}`, () => agrupar(B.base, grupos)), T = verdade(`${base}:${d}`, B, K, 'l2'), R = T.map((_, j) => porRegioes(B.base, G, B.cons, j, K, Math.min(visitas, grupos)));
    return { acerto: media(R.map((r, j) => acertos(T[j], r.achou))), trabalho: media(R.map(r => r.medidas)) / B.base.n };
  },
  caminhos({ M, ef, base = 'textos', d = 384 }) {
    const B = bando(base, d), G = uma(`h:${base}:${d}:${M}`, () => grafo(B.base, M, 64)), T = verdade(`${base}:${d}`, B, K, 'l2'), R = T.map((_, j) => porCaminhos(B.base, G, B.cons, j, K, ef));
    return { acerto: media(R.map((r, j) => acertos(T[j], r.achou))), trabalho: media(R.map(r => r.medidas)) / B.base.n, ligacoes: G.ligacoes / B.base.n };
  },
  tinta({ bits, cand, base = 'textos' }) {
    const B = bando(base), { base: b, cons: c } = B, Z = uma(`q:${base}:${bits}`, () => codificar(b, bits)), T = verdade(`${base}:384`, B, K, 'l2'), cb = { ...b, X: Z.X };
    const R = T.map((t, j) => { const v = { n: 1, d: b.d, X: Float32Array.from(Z.q(c.X.slice(j * b.d, j * b.d + b.d))) }, p = exata(cb, v, 0, Math.max(K, cand || 0)); return acertos(t, cand ? menores(p.map(([, i]) => [l2(b.X, i, c.X, j, b.d), i]), K) : p.slice(0, K)); });
    return { acerto: media(R), memoria: bits / 32, completos: cand || 0 };
  },
  // filtro por assunto: antes, depois ou junto com a busca por regiões. rara: um assunto com poucos textos
  filtro({ modo, cand = 10, assunto }) {
    const B = bando('textos'), vale = i => assuntos[i] === assunto, G = uma('g:textos:384:16', () => agrupar(B.base, 16)); let cheias = 0; const ac = [], med = [], qtd = [];
    for (let j = 0; j < B.cons.n; j++) {
      const t = menores(exata(B.base, B.cons, j, B.base.n).filter(x => vale(x[1])), 5); let r;
      if (modo === 'antes') { r = { achou: t, medidas: assuntos.filter(a => a === assunto).length }; }
      else if (modo === 'depois') { const x = porRegioes(B.base, G, B.cons, j, cand, 6); r = { achou: x.achou.filter(y => vale(y[1])).slice(0, 5), medidas: x.medidas }; }
      else r = porRegioes(B.base, G, B.cons, j, 5, 6, vale);
      ac.push(acertos(t, r.achou)); med.push(r.medidas / B.base.n); qtd.push(r.achou.length); if (r.achou.length === 5) cheias++;
    }
    return { acerto: media(ac), trabalho: media(med), voltam: media(qtd) };
  },
  // regiões desenhadas com o bando antigo e usadas depois que chegou um assunto novo
  estacoes({ mapa, visitas }) {
    const B = bando('textos'), b = B.base, novas = Array.from({ length: B.cons.n }, (_, j) => j).filter(j => consultaNova[j]);
    const G = uma(`e:${mapa}`, () => { if (mapa === 'novo') return agrupar(b, 16); const g = agrupar(textos.antigos, 16), dono = new Int32Array(b.n); for (let i = 0; i < b.n; i++) dono[i] = maisPerto(b.X, i, g.C, 16, b.d); return { ...g, dono }; });
    const T = verdade('textos:384', B, K, 'l2'), R = T.map((t, j) => { const r = porRegioes(b, G, B.cons, j, K, visitas); return [acertos(t, r.achou), r.medidas / b.n]; }), velhas = R.filter((_, j) => !consultaNova[j]);
    return { antigas: media(velhas.map(r => r[0])), novas: media(novas.map(j => R[j][0])), acerto: media(R.map(r => r[0])), trabalho: media(R.map(r => r[1])) };
  },
};
let assuntos = [], consultaNova = [];
export function porAssuntos(a, c) { assuntos = a; consultaNova = c; }
export function experimento(lab, v) { return uma(`x:${lab}:${JSON.stringify(v)}`, () => LAB[lab](v)); }
export const precisaTextos = (lab, v) => ['sombra', 'tinta', 'filtro', 'estacoes'].includes(lab) || (['regioes', 'caminhos'].includes(lab) && !v.base) || v.base === 'textos';
