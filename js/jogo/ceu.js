// Starling.vec: o céu. Poucas aves no papel, uma consulta e uma régua. Cada ave medida vira um traço de tinta, e traço é trabalho.
// O objetivo é ter medido as k vizinhas verdadeiras sem passar do número de traços permitido. Quatro jeitos de voar:
//   livre     medir qualquer ave
//   pivo      cada ave já mostra a distância até uma referência; dá para descartar sem medir
//   regioes   abrir uma região mede tudo o que está dentro dela
//   caminhos  só dá para ir a uma ave ligada à atual; chegar mede as vizinhas dela
// Aves são botões de verdade (teclado e leitor de tela); a tabela ao lado diz tudo o que o desenho mostra.
import { tx, L } from './i18n.js';
import { h, s, rico, limpar, anunciar } from './ui.js';

const REGUA = {
  l2: (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]),
  l1: (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]),
  cos: (a, b) => 1 - (a[0] * b[0] + a[1] * b[1]) / (Math.hypot(...a) * Math.hypot(...b)),
};
const NOMES = { l2: () => L('distância euclidiana', 'Euclidean distance'), l1: () => L('distância Manhattan', 'Manhattan distance'), cos: () => L('distância de cosseno', 'cosine distance') };
const n2 = (x, r) => x.toFixed(r === 'cos' ? 3 : 1).replace('.', L(',', '.'));
// uma ave de longe, em três toques: corpo e duas asas
const AVE = 'M12 0Q8 2.4 1 2.1Q-5 1.7-12 2.6L-11-1.7Q-5-1.9 1-2.1Q8-2.5 12 0ZM6 0Q4 4.6 3 7Q-1 11-8 16Q-5 8-4.500 .5ZM6 0Q4-4.200 3-6Q0-10-5-14Q-4-7-4.500-.5Z';

export function verdadeiros(ex) { const f = REGUA[ex.medida]; return ex.pontos.map((p, i) => [f(p.p, ex.consulta), i]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).slice(0, ex.k).map(x => x[1]); }

export function ceu(ex) {
  const f = REGUA[ex.medida], K = ex.k, [W, H] = ex.papel || [100, 70], certos = verdadeiros(ex), modo = ex.modo || 'livre';
  const nome = i => tx(ex.pontos[i].t), viz = i => (ex.ligacoes || []).filter(l => l.includes(i)).map(l => (l[0] === i ? l[1] : l[0]));
  let medidas = [], atual = null, abertas = [], travado = false;
  const X = p => p[0] / W * 100, Y = p => 100 - p[1] / H * 100;
  const tracos = s('g'), fio = s('g'), svg = s('svg', { class: 'ceu-svg', viewBox: '0 0 100 100', preserveAspectRatio: 'none', 'aria-hidden': 'true' });
  const lin = (a, b, cls) => s('line', { x1: X(a), y1: Y(a), x2: X(b), y2: Y(b), class: cls, 'vector-effect': 'non-scaling-stroke' });
  for (const l of ex.cercas || []) svg.append(lin(l[0], l[1], 'cerca'));
  for (const [a, b] of ex.ligacoes || []) svg.append(lin(ex.pontos[a].p, ex.pontos[b].p, 'ligacao'));
  if (ex.eixos) svg.append(lin([0, 0], [W, 0], 'eixo'), lin([0, 0], [0, H], 'eixo'));
  if (ex.medida === 'cos') svg.append(lin([0, 0], ex.consulta, 'raio cons'), ...ex.pontos.map(p => lin([0, 0], p.p, 'raio')));
  svg.append(fio, tracos);
  const passaro = (cls, giro) => s('svg', { viewBox: '-17 -17 34 34', class: `ave ${cls}`, 'aria-hidden': 'true' }, s('path', { d: AVE, transform: `rotate(${giro})` }));
  const aves = ex.pontos.map((p, i) => h('button', { type: 'button', class: 'ave-bt', onclick: () => tocar(i) }, passaro('', (i * 47) % 60 - 40), h('span', { class: 'ave-t' }, nome(i))));
  const lugar = (el, p) => { el.style.left = `${X(p)}%`; el.style.top = `${Y(p)}%`; return el; };
  aves.forEach((el, i) => lugar(el, ex.pontos[i].p));
  const q = lugar(h('span', { class: 'ave-cons' }, passaro('cons', -25), h('span', { class: 'ave-t' }, tx(ex.nomeConsulta) || L('consulta', 'query'))), ex.consulta);
  const ref = ex.pivo ? lugar(h('span', { class: 'ave-ref' }, h('span', { class: 'ref-m', 'aria-hidden': 'true' }), h('span', { class: 'ave-t' }, L('referência', 'reference'))), ex.pivo) : null;
  const regs = (ex.regioes || []).map((r, i) => { const b = h('button', { type: 'button', class: 'btn vazado mini', onclick: () => abrir(i) }); return b; });
  const conta = h('p', { class: 'ceu-conta' }), tab = h('div', { class: 'ceu-tab' }), papel = h('div', { class: `ceu-papel${ex.medida === 'cos' ? ' leque' : ''}` }, svg, ref, q, aves);
  papel.style.aspectRatio = `${W} / ${H}`;

  // medidas do papel na tela, para os traços pararem na borda das aves e os nomes fugirem de aves, traços e cercas
  const tela = () => { const w = papel.clientWidth || 460; return [w, w * H / W]; };
  const px = p => { const [w, a] = tela(); return [X(p) / 100 * w, Y(p) / 100 * a]; }, volta = ([x, y]) => { const [w, a] = tela(); return `${(x / w * 100).toFixed(2)},${(y / a * 100).toFixed(2)}`; };
  const encurta = (a, b, r) => { const d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, k = Math.min(r / d, .45); return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]; };
  function traco(i) {
    const Q = px(ex.consulta), P = px(ex.pontos[i].p), m = ex.medida === 'l1' ? [px([ex.pontos[i].p[0], ex.consulta[1]])] : [], perto = (u, v) => Math.hypot(u[0] - v[0], u[1] - v[1]) < 6, meio = m.filter(z => !perto(z, Q) && !perto(z, P)), r = tela()[0] < 380 ? 15 : 21, L_ = [Q, ...meio, P];
    L_[0] = encurta(L_[0], L_[1], r + 2); L_[L_.length - 1] = encurta(L_[L_.length - 1], L_[L_.length - 2], r - 2);
    return s('polyline', { points: L_.map(volta).join(' '), class: 'medida', 'vector-effect': 'non-scaling-stroke' });
  }
  function nomes() {
    const [w, a] = tela(), mini = w < 380, r = mini ? 13 : 17, cx = (p, l, t) => [p[0] - l / 2, p[1] - t / 2, l, t], toca = (A, B) => Math.max(0, Math.min(A[0] + A[2], B[0] + B[2]) - Math.max(A[0], B[0])) * Math.max(0, Math.min(A[1] + A[3], B[1] + B[3]) - Math.max(A[1], B[1]));
    const corta = (A, u, v) => { let n = 0; for (let k = 0; k <= 40; k++) { const x = u[0] + (v[0] - u[0]) * k / 40, y = u[1] + (v[1] - u[1]) * k / 40; if (x > A[0] - 1 && x < A[0] + A[2] + 1 && y > A[1] - 1 && y < A[1] + A[3] + 1) n++; } return n; };
    const raio = i => aves[i].classList.contains('aqui') ? (mini ? 21 : 25) : aves[i].classList.contains('top') ? r + 4 : r;
    const Q = px(ex.consulta), PS = ex.pontos.map(p => px(p.p)), corpos = [cx(Q, r * 2.5, r * 2), ...PS.map((p, i) => { const g = raio(i); return cx(p, g * 1.95, g * 1.95); })], postos = [];
    const linhas = [...PS.map((p, i) => [Q, p, medidas.includes(i) ? 14 : .4]), ...(ex.cercas || []).map(l => [px(l[0]), px(l[1]), 16]), ...(ex.ligacoes || []).map(([i, j]) => [PS[i], PS[j], 3])];
    // o nome da consulta pode ir para longe, com um fio até a ave; o fio sai da ponta do nome mais próxima e não passa por cima de outra ave
    const longe = (l, R_) => [2.3, 2.7, 3.1, 3.6].flatMap(a => [-1.1, -.8, -.5, -.25, 0, .25, .5, .8, 1.1].flatMap(b => [1, -1].map(v => [14 + a + Math.abs(b) + (v < 0 ? 1 : 0), b * l, v * a * R_])));
    const fioDe = (p, dx, dy, l) => { const alvo = [p[0] + Math.max(dx - l / 2 + 5, Math.min(dx + l / 2 - 5, 0)), p[1] + dy - Math.sign(dy) * 9]; return [encurta(p, alvo, r), alvo]; };
    const por = (el, p, eu, alto) => {
      const t = el.querySelector('.ave-t'), l = t.offsetWidth || 10, th = t.offsetHeight || 14, R_ = alto ? r + 4 : eu > 0 ? raio(eu - 1) : r; let melhor = null;
      for (const [k, dx, dy] of [...(eu === 0 ? longe(l, R_) : []), [0, 0, R_ + th / 2 + 1], [1, 0, -R_ - th / 2 - 1], [2, R_ + l / 2 + 3, 0], [3, -R_ - l / 2 - 3, 0], [4, R_ * .8 + l / 2, R_ * .8 + 3], [5, -R_ * .8 - l / 2, R_ * .8 + 3], [6, R_ * .8 + l / 2, -R_ * .8 - 3], [7, -R_ * .8 - l / 2, -R_ * .8 - 3], ...[1, -1].flatMap(a => [1, -1].map(b => [8, a * (R_ * .95 + l / 2), b * R_ * .45]))]) {
        const A = cx([p[0] + dx, p[1] + dy], l, th), fora = A[0] < 2 || A[1] < 2 || A[0] + l > w - 2 || A[1] + th > a - 2;
        const n = k * .4 + (fora ? 400 : 0) + corpos.reduce((z, B, i) => z + (i === eu ? 0 : toca(A, B)), 0) + postos.reduce((z, B) => z + toca(A, B) * 2, 0) + linhas.reduce((z, [u, v, peso]) => z + corta(A, u, v) * peso, 0) + (k >= 14 ? 10 + corpos.reduce((z, B, i) => z + (i ? corta([B[0] + B[2] * .14, B[1] + B[3] * .14, B[2] * .72, B[3] * .72], ...fioDe(p, dx, dy, l)) * 40 : 0), 0) : 0);
        if (!melhor || n < melhor[0]) melhor = [n, dx, dy, A, k];
      }
      t.style.marginLeft = `${melhor[1]}px`; t.style.marginTop = `${melhor[2]}px`; const m = alto ? 9 : 6; postos.push([melhor[3][0] - m, melhor[3][1] - 2, melhor[3][2] + 2 * m, melhor[3][3] + 4]); return melhor;
    };
    const m0 = por(q, Q, 0, true); fio.replaceChildren(); // nome longe da consulta: um fio curto liga os dois
    if (m0[4] >= 14) { const [u, v] = fioDe(Q, m0[1], m0[2], m0[3][2]); fio.append(s('polyline', { class: 'ceu-fio', 'vector-effect': 'non-scaling-stroke', points: `${volta(u)} ${volta(v)}` })); }
    if (ref) por(ref, px(ex.pivo), -1); const base = postos.length, custo = aves.map((el, i) => por(el, PS[i], i + 1)[0]);
    if (Math.max(...custo) > 12) { postos.length = base; aves.map((_, i) => i).sort((i, j) => custo[j] - custo[i]).forEach(i => por(aves[i], PS[i], i + 1)); } // quem ficou apertado escolhe primeiro
  }
  function medir(ids) { const novas = ids.filter(i => !medidas.includes(i)); medidas.push(...novas); return novas; }
  function dizer(novas) { anunciar(novas.map(i => `${nome(i)}: ${n2(f(ex.pontos[i].p, ex.consulta), ex.medida)}`).join('; ') + '. ' + L(`${medidas.length} traços`, `${medidas.length} strokes`)); }
  function tocar(i) {
    if (travado) return;
    if (modo === 'regioes') return;
    if (modo === 'caminhos') { if (i === atual || !viz(atual).includes(i)) return; atual = i; const nv = medir(viz(i)); pintar(); dizer(nv.length ? nv : [i]); aves[i].focus(); return; }
    const nv = medir([i]); pintar(); if (nv.length) dizer(nv);
  }
  function abrir(r) { if (travado || abertas.includes(r)) return; abertas.push(r); const nv = medir(ex.regioes[r].ids); pintar(); dizer(nv); }
  function pintar() {
    tracos.replaceChildren(...medidas.map(traco));
    const ord = [...medidas].sort((a, b) => f(ex.pontos[a].p, ex.consulta) - f(ex.pontos[b].p, ex.consulta)), top = new Set(ord.slice(0, K));
    aves.forEach((b, i) => {
      const m = medidas.includes(i), pode = modo === 'livre' || modo === 'pivo' ? !m : modo === 'caminhos' ? viz(atual).includes(i) : false;
      b.classList.toggle('medida', m); b.classList.toggle('top', top.has(i)); b.classList.toggle('aqui', i === atual); b.setAttribute('aria-disabled', String(!pode || travado));
      const d = m ? n2(f(ex.pontos[i].p, ex.consulta), ex.medida) : null, dr = ex.pivo ? n2(REGUA.l2(ex.pontos[i].p, ex.pivo), 'l2') : null;
      const est = [nome(i), dr ? L(`a ${dr} da referência`, `${dr} from the reference`) : '', m ? L(`medida: ${d}`, `measured: ${d}`) : L('não medida', 'not measured'), top.has(i) ? L('entre as mais próximas até agora', 'among the nearest so far') : '', i === atual ? L('você está aqui', 'you are here') : ''].filter(Boolean).join(', ');
      b.setAttribute('aria-label', est);
    });
    nomes();
    regs.forEach((b, i) => { const r = ex.regioes[i], ab = abertas.includes(i); b.disabled = ab || travado; b.textContent = `${tx(r.t)} (${ab ? L('aberta', 'open') : L(`${r.ids.length} aves`, `${r.ids.length} birds`)})`; });
    limpar(conta).append(h('b', {}, String(medidas.length)), ' ', medidas.length === 1 ? L('traço', 'stroke') : L('traços', 'strokes'), ex.max ? L(` de ${ex.max} permitidos`, ` of ${ex.max} allowed`) : '');
    conta.classList.toggle('passou', !!ex.max && medidas.length > ex.max);
    const linhas = modo === 'pivo' ? ex.pontos.map((_, i) => i) : ord;
    limpar(tab).append(linhas.length ? h('table', { class: 'tab-papel' }, h('caption', {}, L(`Caderno: ${NOMES[ex.medida]()}`, `Notebook: ${NOMES[ex.medida]()}`)),
      h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, L('Ave', 'Bird')), ex.pivo ? h('th', { scope: 'col', class: 'num' }, L('até a referência', 'to reference')) : null, h('th', { scope: 'col', class: 'num' }, L('até a consulta', 'to query')))),
      h('tbody', {}, linhas.map(i => h('tr', { class: top.has(i) ? 'top' : null }, h('th', { scope: 'row' }, nome(i), top.has(i) ? h('span', { class: 'marca-top' }, h('span', { 'aria-hidden': 'true' }, ' ●'), h('span', { class: 'visualmente-oculto' }, L(' entre as mais próximas', ' among the nearest'))) : null),
        ex.pivo ? h('td', { class: 'num' }, n2(REGUA.l2(ex.pontos[i].p, ex.pivo), 'l2')) : null, h('td', { class: 'num' }, medidas.includes(i) ? n2(f(ex.pontos[i].p, ex.consulta), ex.medida) : '?')))))
      : h('p', { class: 'small' }, modo === 'regioes' ? L('Abra uma região para medir as aves dela.', 'Open a region to measure its birds.') : L('Toque numa ave para medir a distância até a consulta.', 'Tap a bird to measure its distance to the query.')));
  }
  function zerar() { medidas = []; abertas = []; atual = modo === 'caminhos' ? ex.inicio : null; if (modo === 'caminhos') medir([ex.inicio, ...viz(ex.inicio)]); pintar(); }
  zerar();
  new ResizeObserver(() => { nomes(); tracos.replaceChildren(...medidas.map(traco)); }).observe(papel); document.fonts?.ready.then(nomes);
  return {
    el: h('div', { class: 'ceu' }, h('div', { class: 'ceu-esq' }, papel, regs.length ? h('div', { class: 'ceu-regs', role: 'group', 'aria-label': L('Regiões', 'Regions') }, regs) : null, ex.legenda ? rico(ex.legenda, 'p', { class: 'small' }) : null), h('div', { class: 'ceu-dir' }, conta, tab)),
    focar: () => regs[0] || aves[0], valores: () => [...medidas],
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (!travado) zerar(); } }, L('Recomeçar', 'Start over')),
    conferir() {
      if (!medidas.length || (modo === 'caminhos' && atual === ex.inicio)) return { vazio: modo === 'caminhos' ? L('Voe para uma ave ligada à atual antes de verificar.', 'Fly to a bird linked to the current one before checking.') : L('Meça pelo menos uma ave antes de verificar.', 'Measure at least one bird before checking.') };
      const falta = certos.filter(i => !medidas.includes(i)).length, demais = ex.max ? medidas.length - ex.max : 0;
      if (!falta && demais <= 0) return { ok: true, detalhe: `tracos ${medidas.length}` };
      return { ok: false, quase: !falta, detalhe: `falta ${falta} demais ${Math.max(0, demais)}`, porque: falta ? ex.porqueFalta : ex.porqueDemais,
        msg: falta ? L(`${falta === 1 ? 'Uma vizinha verdadeira ficou' : `${falta} vizinhas verdadeiras ficaram`} sem medir.`, `${falta === 1 ? 'One true neighbour was' : `${falta} true neighbours were`} left unmeasured.`) : L(`As vizinhas estão certas, mas foram ${demais} ${demais === 1 ? 'traço' : 'traços'} a mais. Recomece e descarte antes de medir.`, `The neighbours are right, but it took ${demais} extra ${demais === 1 ? 'stroke' : 'strokes'}. Start over and discard before measuring.`) };
    },
    travar() { travado = true; pintar(); },
  };
}
