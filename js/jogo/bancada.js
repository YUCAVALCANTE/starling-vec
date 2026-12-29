// Starling.vec: a bancada. A pessoa prevê, escolhe a configuração, roda e lê o caderno. As contas são de verdade (js/jogo/vetores.js),
// com semente fixa. Cada rodada vira uma linha do caderno; o desenho vem depois da tabela, nunca no lugar dela.
import { tx, L } from './i18n.js';
import { h, s, rico, limpar, anunciar } from './ui.js';
import { experimento, precisaTextos } from './vetores.js';
import { comTextos } from './textos.js';

const pct = x => { const v = x * 100; return `${(v > 0 && v < 1 || v > 99 && v < 100 ? v.toFixed(1) : v.toFixed(0)).replace('.', L(',', '.'))}%`; };
const num = x => x.toFixed(1).replace('.', L(',', '.'));
export const MEDIDAS = {
  acerto: [() => L('Acerto', 'Recall'), pct], trabalho: [() => L('Trabalho', 'Work'), pct], descarte: [() => L('Descartadas sem medir', 'Discarded unmeasured'), pct],
  memoria: [() => L('Memória', 'Memory'), pct], razao: [() => L('Mais próxima ÷ mediana', 'Nearest ÷ median'), pct], espalha: [() => L('Espalhamento', 'Spread'), pct],
  dim: [() => L('Direções estimadas', 'Estimated directions'), num], de: [() => L('Menor das 8', 'Lowest of 8'), num], ate: [() => L('Maior das 8', 'Highest of 8'), num],
  ligacoes: [() => L('Ligações por texto', 'Links per text'), num], voltam: [() => L('Resultados que voltam', 'Results returned'), x => L(`${num(x)} de 5`, `${num(x)} of 5`)],
  antigas: [() => L('Acerto, assuntos antigos', 'Recall, old subjects'), pct], novas: [() => L('Acerto, assuntos novos', 'Recall, new subjects'), pct],
};
let serie = 0;
const cumpre = (r, m) => m.op === '>=' ? r[m.m] >= m.x - 1e-9 : r[m.m] <= m.x + 1e-9;

// uma barra é uma pincelada de tinta, seca no topo; a imagem é cortada embaixo, na altura da barra
const barra = (x, y, l, i) => s('image', { href: `img/barra-${i % 3}.webp`, x, y, width: l, height: 100 - y, preserveAspectRatio: 'xMidYMin slice' });
export function desenho(tipo, rodadas, metas = []) {
  const u = rodadas[rodadas.length - 1]; if (!u) return null;
  if (tipo === 'hist') {
    const m = Math.max(...u.r.hist); return h('figure', { class: 'graf' }, s('svg', { viewBox: '0 0 260 120', role: 'img', 'aria-label': L(`Histograma das distâncias. A mais próxima fica a ${pct(u.r.razao)} da mediana.`, `Histogram of distances. The nearest sits at ${pct(u.r.razao)} of the median.`) },
      u.r.hist.map((v, i) => v ? barra(10 + i * 10, 100 - v / m * 90, 9.4, i) : null), s('line', { x1: 8, x2: 252, y1: 100, y2: 100, class: 'eixo' }), s('line', { x1: 130, x2: 130, y1: 6, y2: 104, class: 'guia' }), s('text', { x: 10, y: 114 }, L('perto', 'near')), s('text', { x: 130, y: 114, 'text-anchor': 'middle' }, L('mediana', 'median')), s('text', { x: 250, y: 114, 'text-anchor': 'end' }, L('longe', 'far'))),
    h('figcaption', { class: 'small' }, L('Distâncias da consulta a todo o bando, na última rodada.', 'Distances from the query to the whole flock, last run.')));
  }
  const ex = tipo === 'memoria' ? 'memoria' : 'trabalho', X = v => 44 + Math.min(1.05, v) * 195, Y = v => 112 - v * 90, alvo = metas.find(m => m.m === 'acerto' && m.op === '>=');
  return h('figure', { class: 'graf' }, s('svg', { viewBox: '0 0 260 138', role: 'img', 'aria-label': rodadas.map((r, i) => `${i + 1}: ${MEDIDAS.acerto[0]()} ${pct(r.r.acerto)}, ${MEDIDAS[ex][0]()} ${pct(r.r[ex])}`).join('; ') },
    s('line', { x1: 32, x2: 254, y1: 112, y2: 112, class: 'eixo' }), s('line', { x1: 32, x2: 32, y1: 14, y2: 112, class: 'eixo' }), alvo ? s('line', { x1: 32, x2: 254, y1: Y(alvo.x), y2: Y(alvo.x), class: 'guia' }) : null,
    [0, .5, 1].map(v => [s('text', { x: 28, y: Y(v) + 3, 'text-anchor': 'end' }, `${v * 100}%`), s('text', { x: X(v), y: 123, 'text-anchor': 'middle' }, `${v * 100}%`)]),
    s('text', { x: 254, y: 134, 'text-anchor': 'end' }, `${MEDIDAS[ex][0]()} →`), s('text', { x: 6, y: 8 }, `↑ ${MEDIDAS.acerto[0]()}`),
    rodadas.map((r, i) => s('g', {}, s('circle', { cx: X(r.r[ex]), cy: Y(r.r.acerto), r: 6.6, class: i === rodadas.length - 1 ? 'ponto ultimo' : 'ponto' }), s('text', { x: X(r.r[ex]), y: Y(r.r.acerto) + 3, 'text-anchor': 'middle', class: 'pn' }, String(i + 1))))),
  h('figcaption', { class: 'small' }, L('Cada ponto é uma rodada. Bom é ficar no alto e à esquerda.', 'Each dot is a run. Up and to the left is better.')));
}

export function bancada(ex) {
  const n = ++serie, v = Object.fromEntries(ex.campos.map(c => [c.id, c.ini ?? null])), rodadas = []; let previu = null, rodando = false, travado = false, sujo = true;
  const volta = h('div', { class: 'ms-volta' }), entradas = [], estado = h('p', { class: 'cd-estado', role: 'status' });
  const aviso = h('p', { class: 'ms-aviso', hidden: true }, L('Você mudou a configuração. Rode de novo.', 'You changed the setup. Run it again.'));
  const opcoes = (nome, ops, marcado, aoMudar) => ops.map((o, i) => { const id = `${nome}-${i}`, inp = h('input', { type: 'radio', name: nome, id, value: String(i), onchange: () => aoMudar(i) }); if (marcado === i) inp.checked = true; return h('div', { class: 'ms-op' }, inp, h('label', { for: id }, rico(o, 'span'))); });
  const prever = ex.prever ? h('fieldset', { class: 'ms-campo um prever' }, h('legend', {}, L('Antes de rodar: ', 'Before running: '), rico(ex.prever.q, 'span')), opcoes(`pv${n}`, ex.prever.ops, null, i => { if (rodadas.length) return; previu = i; })) : null;
  const campos = ex.campos.map((c, ci) => { const f = h('fieldset', { class: 'ms-campo um' }, h('legend', {}, tx(c.rot)), c.nota ? rico(c.nota, 'p', { class: 'small' }) : null, h('div', { class: 'ms-ops' }, opcoes(`bc${n}-${ci}`, c.ops.map(o => o.t), c.ops.findIndex(o => o.v === v[c.id]), i => { v[c.id] = c.ops[i].v; if (rodadas.length) { sujo = true; aviso.hidden = false; volta.classList.add('velha'); } }))); entradas.push([c, f]); return f; });
  const rot = (id, x) => tx(ex.campos.find(c => c.id === id).ops.find(o => o.v === x).t).replace(/[*`]/g, '');
  const metas = h('ul', { class: 'bc-metas' });
  const cobre = () => Object.entries(ex.cobrir || {}).map(([id, vs]) => [id, vs.filter(x => !rodadas.some(r => r.v[id] === x))]).filter(x => x[1].length);
  function pintarMetas() {
    const u = sujo ? null : rodadas[rodadas.length - 1], li = (ok, x) => h('li', { class: ok ? 'passou' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '), h('span', { class: 'visualmente-oculto' }, ok ? L('Cumprido: ', 'Met: ') : L('Falta: ', 'To do: ')), rico(x, 'span'));
    limpar(metas).append((ex.metas || []).map(m => li(u && cumpre(u.r, m), m.t)), ex.cobrir ? li(!cobre().length, ex.cobrirTx) : null);
  }
  function mostrar() {
    limpar(volta).append(h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Caderno de rodadas', 'Notebook of runs') }, h('table', { class: 'tab-papel bc-tab' + (ex.campos.length === 1 ? ' um-campo' : '') + (ex.campos.length + ex.colunas.length > 4 ? ' apertada' : '') }, h('caption', {}, L('Caderno', 'Notebook')), h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, '#'), ex.campos.map(c => h('th', { scope: 'col' }, tx(c.curto || c.rot))), ex.colunas.map(k => h('th', { scope: 'col', class: 'num' }, MEDIDAS[k][0]())))),
      h('tbody', {}, rodadas.map((r, i) => h('tr', { class: i === rodadas.length - 1 ? 'ultima' : null }, h('th', { scope: 'row' }, String(i + 1)), ex.campos.map(c => h('td', { 'data-rot': tx(c.curto || c.rot), class: rot(c.id, r.v[c.id]).length > 7 ? 'larga' : null }, rot(c.id, r.v[c.id]))), ex.colunas.map(k => h('td', { class: 'num', 'data-rot': MEDIDAS[k][0]() }, MEDIDAS[k][1](r.r[k])))))))),
      ex.graf ? desenho(ex.graf, rodadas, ex.metas) : null,
      ex.prever && previu != null ? h('p', { class: 'bc-previu' }, h('b', {}, previu === ex.prever.certa ? L('Sua previsão bateu. ', 'Your prediction held. ') : L('Não foi o que você previu. ', 'Not what you predicted. ')), rico(ex.prever.fim, 'span')) : null);
  }
  async function executa() {
    if (rodando || travado) return;
    const f = ex.campos.filter(c => v[c.id] == null); if (f.length) { estado.textContent = L(`Falta escolher: ${f.map(c => tx(c.rot)).join(', ')}.`, `Still to choose: ${f.map(c => tx(c.rot)).join(', ')}.`); return; }
    if (ex.prever && previu == null) { estado.textContent = L('Primeiro marque a sua previsão. Errar aqui não conta contra você.', 'Mark your prediction first. Getting it wrong costs nothing.'); return; }
    rodando = true; bt.disabled = true; const p = { ...ex.fixos, ...v }; estado.textContent = L('Medindo…', 'Measuring…');
    try { if (precisaTextos(ex.lab, p)) await comTextos(); } catch { estado.textContent = L('Os textos não baixaram. Confira a internet e rode de novo.', 'The texts didn\'t download. Check your connection and run again.'); rodando = false; bt.disabled = false; return; }
    await new Promise(ok => setTimeout(ok, 30)); // deixa a tela mostrar "Medindo…"
    const r = experimento(ex.lab, p), igual = rodadas.findIndex(x => JSON.stringify(x.v) === JSON.stringify(v)); if (igual >= 0) rodadas.splice(igual, 1); rodadas.push({ v: { ...v }, r }); if (rodadas.length > (ex.livre ? 60 : 9)) rodadas.shift(); ex.aoRodar?.(rodadas.length);
    rodando = false; bt.disabled = travado; sujo = false; aviso.hidden = true; volta.classList.remove('velha'); estado.textContent = '';
    prever?.querySelectorAll('input').forEach(i => { i.disabled = true; });
    mostrar(); pintarMetas(); anunciar(ex.colunas.map(k => `${MEDIDAS[k][0]()}: ${MEDIDAS[k][1](r[k])}`).join('; '));
  }
  const bt = h('button', { type: 'button', class: 'btn tinta ms-soltar', onclick: executa }, L('Rodar', 'Run'));
  const vazia = () => limpar(volta).append(h('div', { class: 'ms-vazia' }, h('img', { src: 'img/mesa/oficina.webp', alt: '', width: 240, height: 240 }), h('p', {}, L('O caderno está em branco. Escolha a configuração e rode.', 'The notebook is blank. Choose a setup and run it.'))));
  vazia(); pintarMetas();
  const por = nv => { for (const [c, f] of entradas) { v[c.id] = nv[c.id] ?? null; f.querySelectorAll('input').forEach((i, k) => { i.checked = c.ops[k].v === v[c.id]; }); } };
  return {
    el: h('div', { class: 'mesa' }, h('div', { class: 'ms-bilhete' }, ex.livre ? null : h('div', { class: 'ms-pedido' }, h('p', { class: 'q-tit' }, L('O que se pede', 'The goal')), metas), prever, campos, bt, estado), h('div', { class: 'ms-lado' }, aviso, volta)),
    focar: () => bt, valores: () => ({ ...v }),
    // o caderno como planilha: uma linha por rodada, com as medidas sem arredondar
    csv() { const q = x => `"${String(x).replaceAll('"', '""')}"`; return [[...ex.campos.map(c => tx(c.curto || c.rot)), ...ex.colunas.map(k => MEDIDAS[k][0]())].map(q).join(','), ...rodadas.map(r => [...ex.campos.map(c => q(rot(c.id, r.v[c.id]))), ...ex.colunas.map(k => r.r[k].toFixed(4))].join(','))].join('\r\n'); },
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (travado) return; por(Object.fromEntries(ex.campos.map(c => [c.id, c.ini ?? null]))); rodadas.length = 0; sujo = true; aviso.hidden = true; vazia(); pintarMetas(); } }, L('Limpar o caderno', 'Clear the notebook')),
    conferir() {
      if (!rodadas.length || sujo) return { vazio: L('Rode a configuração escolhida antes de verificar.', 'Run the chosen setup before checking.') };
      const u = rodadas[rodadas.length - 1], fm = (ex.metas || []).filter(m => !cumpre(u.r, m)), fc = cobre();
      if (!fm.length && !fc.length) return { ok: true, detalhe: `rodadas ${rodadas.length}` };
      return { ok: false, quase: fm.length + fc.length === 1 && rodadas.length > 1, detalhe: `metas ${fm.length}`, porque: fm[0]?.porque,
        msg: fm.length ? L('A última rodada ainda não cumpre tudo o que se pede. Veja a lista com ○.', 'The last run doesn\'t meet everything yet. See the list with ○.') : L(`Falta rodar também: ${fc.flatMap(([id, vs]) => vs.map(x => rot(id, x))).join(', ')}.`, `Still to run: ${fc.flatMap(([id, vs]) => vs.map(x => rot(id, x))).join(', ')}.`) };
    },
    travar() { travado = true; bt.disabled = true; entradas.forEach(([, f]) => f.querySelectorAll('input').forEach(i => { i.disabled = true; })); },
  };
}
