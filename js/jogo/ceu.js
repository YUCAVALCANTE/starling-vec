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
  const tracos = s('g'), svg = s('svg', { class: 'ceu-svg', viewBox: '0 0 100 100', preserveAspectRatio: 'none', 'aria-hidden': 'true' });
  const lin = (a, b, cls) => s('line', { x1: X(a), y1: Y(a), x2: X(b), y2: Y(b), class: cls, 'vector-effect': 'non-scaling-stroke' });
  for (const l of ex.cercas || []) svg.append(lin(l[0], l[1], 'cerca'));
  for (const [a, b] of ex.ligacoes || []) svg.append(lin(ex.pontos[a].p, ex.pontos[b].p, 'ligacao'));
  if (ex.eixos) svg.append(lin([0, 0], [W, 0], 'eixo'), lin([0, 0], [0, H], 'eixo'));
  if (ex.medida === 'cos') svg.append(lin([0, 0], ex.consulta, 'raio cons'), ...ex.pontos.map(p => lin([0, 0], p.p, 'raio')));
  svg.append(tracos);
  const passaro = (cls, giro) => s('svg', { viewBox: '-17 -17 34 34', class: `ave ${cls}`, 'aria-hidden': 'true' }, s('path', { d: AVE, transform: `rotate(${giro})` }));
  const aves = ex.pontos.map((p, i) => h('button', { type: 'button', class: 'ave-bt', onclick: () => tocar(i) }, passaro('', (i * 47) % 60 - 40), h('span', { class: 'ave-t' }, nome(i))));
  const lugar = (el, p) => { el.style.left = `${X(p)}%`; el.style.top = `${Y(p)}%`; return el; };
  aves.forEach((el, i) => lugar(el, ex.pontos[i].p));
  const q = lugar(h('span', { class: 'ave-cons' }, passaro('cons', -25), h('span', { class: 'ave-t' }, tx(ex.nomeConsulta) || L('consulta', 'query'))), ex.consulta);
  const ref = ex.pivo ? lugar(h('span', { class: 'ave-ref' }, h('span', { class: 'ref-m', 'aria-hidden': 'true' }), h('span', { class: 'ave-t' }, L('referência', 'reference'))), ex.pivo) : null;
  const regs = (ex.regioes || []).map((r, i) => { const b = h('button', { type: 'button', class: 'btn vazado mini', onclick: () => abrir(i) }); return b; });
  const conta = h('p', { class: 'ceu-conta' }), tab = h('div', { class: 'ceu-tab' }), papel = h('div', { class: `ceu-papel${ex.medida === 'cos' ? ' leque' : ''}` }, svg, ref, q, aves);
  papel.style.aspectRatio = `${W} / ${H}`;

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
    tracos.replaceChildren(...medidas.map(i => ex.medida === 'l1' ? s('polyline', { points: [ex.consulta, [ex.pontos[i].p[0], ex.consulta[1]], ex.pontos[i].p].map(p => `${X(p)},${Y(p)}`).join(' '), class: 'medida', 'vector-effect': 'non-scaling-stroke' }) : lin(ex.consulta, ex.pontos[i].p, 'medida')));
    const ord = [...medidas].sort((a, b) => f(ex.pontos[a].p, ex.consulta) - f(ex.pontos[b].p, ex.consulta)), top = new Set(ord.slice(0, K));
    aves.forEach((b, i) => {
      const m = medidas.includes(i), pode = modo === 'livre' || modo === 'pivo' ? !m : modo === 'caminhos' ? viz(atual).includes(i) : false;
      b.classList.toggle('medida', m); b.classList.toggle('top', top.has(i)); b.classList.toggle('aqui', i === atual); b.setAttribute('aria-disabled', String(!pode || travado));
      const d = m ? n2(f(ex.pontos[i].p, ex.consulta), ex.medida) : null, dr = ex.pivo ? n2(REGUA.l2(ex.pontos[i].p, ex.pivo), 'l2') : null;
      const est = [nome(i), dr ? L(`a ${dr} da referência`, `${dr} from the reference`) : '', m ? L(`medida: ${d}`, `measured: ${d}`) : L('não medida', 'not measured'), top.has(i) ? L('entre as mais próximas até agora', 'among the nearest so far') : '', i === atual ? L('você está aqui', 'you are here') : ''].filter(Boolean).join(', ');
      b.setAttribute('aria-label', est);
    });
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
