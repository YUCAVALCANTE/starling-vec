// Starling.vec: a oficina livre. Três mesas, sem nota: procurar por sentido no acervo do jogo, medir os métodos com a configuração
// que quiser (o caderno sai em CSV) e desenhar os próprios números em duas direções (PCA, sai em PNG).
// O arquivo da pessoa é lido e calculado aqui no aparelho. Nada dele é guardado nem enviado.
import { t, tx, L, getLang } from './i18n.js';
import { h, s, limpar, rico, rodape, anunciar } from './ui.js';
import { bancada } from './bancada.js';
import { comTextos } from './textos.js';
import { vizinhos, componentes, l2, duasVizinhas } from './vetores.js';
import * as E from './estado.js';

const JOGOS = { 'gecko-test': ['Testes de software', 'Software testing'], 'heron-arch': ['Arquitetura de software', 'Software architecture'], 'koala-app': ['Aplicativos', 'Mobile apps'], 'orca-ml': ['Modelos em produção', 'Models in production'], 'axolotl-dl': ['Redes neurais', 'Neural networks'], 'collie-dev': ['Agentes de código', 'Coding agents'], 'eel-grid': ['Energia elétrica', 'Electricity'], 'bear-price': ['Preço na padaria', 'Bakery pricing'] };
const op = (v, pt, en) => ({ v, t: { pt, en: en ?? pt } }), nums = v => v.map(x => op(x, String(x)));
const BASES = [op('textos', 'Textos reais', 'Real texts'), op('folha', 'Folha dobrada', 'Folded sheet'), op('nevoa', 'Névoa', 'Fog')], base = { id: 'base', rot: { pt: 'O bando', en: 'The flock' }, ops: BASES, ini: 'textos' };
const c = (id, pt, en, ops, ini, curto) => ({ id, rot: { pt, en }, ops, ini, curto });
const METODOS = [
  { id: 'regioes', nome: ['Regiões (IVF)', 'Regions (IVF)'], colunas: ['acerto', 'trabalho'], graf: 'curva', campos: [base, c('grupos', 'Regiões no índice', 'Regions in the index', nums([4, 8, 16, 32, 64]), 16), c('visitas', 'Regiões abertas', 'Regions opened', nums([1, 2, 4, 8, 16, 32]), 2)] },
  { id: 'caminhos', nome: ['Caminhos (HNSW)', 'Paths (HNSW)'], colunas: ['acerto', 'trabalho', 'ligacoes'], graf: 'curva', campos: [base, c('M', 'Ligações na criação (M)', 'Links at build time (M)', nums([4, 8, 16]), 8, { pt: 'M', en: 'M' }), c('ef', 'Lista na busca (ef)', 'Search list (ef)', nums([10, 20, 40, 80, 160]), 20, { pt: 'ef', en: 'ef' })] },
  { id: 'pivos', nome: ['Referências (triângulo)', 'References (triangle)'], colunas: ['acerto', 'descarte', 'trabalho'], graf: 'curva', campos: [base, c('refs', 'Referências', 'References', nums([1, 2, 8, 32]), 8)] },
  { id: 'tinta', nome: ['Tinta rala (quantização)', 'Light ink (quantisation)'], colunas: ['acerto', 'memoria'], graf: 'memoria', campos: [c('bits', 'Bits por número', 'Bits per number', nums([32, 8, 4, 2, 1]), 8, { pt: 'Bits', en: 'Bits' }), c('cand', 'Candidatos conferidos', 'Candidates rechecked', nums([0, 20, 50, 100, 200]), 0)] },
  { id: 'sombra', nome: ['Sombra (menos direções)', 'Shadow (fewer directions)'], colunas: ['acerto', 'memoria'], graf: 'memoria', campos: [c('metodo', 'Como escolher as direções', 'How to choose directions', [op('pca', 'PCA'), op('sorteio', 'Sorteadas', 'Random'), op('colunas', 'As primeiras colunas', 'The first columns')], 'pca'), c('m', 'Quantas direções', 'How many directions', nums([2, 8, 16, 32, 64, 128]), 32)] },
  { id: 'nevoa', nome: ['Distâncias na névoa', 'Distances in the fog'], colunas: ['razao', 'espalha'], graf: 'hist', campos: [c('forma', 'O bando', 'The flock', BASES.slice(1), 'nevoa'), c('d', 'Números em cada vetor', 'Numbers per vector', nums([2, 8, 32, 128, 384]), 2)] },
];
const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
function baixar(nome, blob) { const a = h('a', { href: URL.createObjectURL(blob), download: nome }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); E.ajustar('oficina', 1); }

// ---------- mesa 1: procurar por sentido ----------
const guardaIdioma = {};
const traco = d => { const e = h('span', { class: 'of-traco', 'aria-hidden': 'true' }, h('i')); e.firstChild.style.width = `${(Math.max(0, 1 - d) * 100).toFixed(0)}%`; return e; }; // mais tinta = mais perto
async function matriz(lingua) {
  if (guardaIdioma[lingua]) return guardaIdioma[lingua];
  const T = await comTextos(), r = await fetch(lingua === 'pt' ? 'conteudo/vetores-pt.bin?v=1' : 'conteudo/vetores.bin?v=1'); if (!r.ok) throw new Error(r.status);
  const q = new Int16Array(await r.arrayBuffer()), e = (lingua === 'pt' ? T.escalaPt : T.escala) / 32767; return guardaIdioma[lingua] = { X: Float32Array.from(q, v => v * e), d: T.d, textos: T.n, T };
}
function mesaBusca() {
  const saida = h('div', { class: 'of-res', role: 'status' }), sel = h('select', { id: 'of-q' }), filtro = h('input', { id: 'of-f', type: 'search', autocomplete: 'off', placeholder: L('Ex.: teste, energia, camada', 'E.g. test, energy, layer') });
  let lingua = 'en', T = null;
  const grupo = h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'of-l' }, [['en', 'Inglês', 'English'], ['pt', 'Português', 'Portuguese']].map(([v, pt, en]) => h('button', { type: 'button', 'aria-pressed': String(v === lingua), onclick: e => { lingua = v; grupo.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === e.currentTarget))); procurar(); } }, L(pt, en))));
  function listar() {
    const f = filtro.value.trim().toLowerCase(), ok = x => !f || `${tx(x.t)} ${tx(x.d)}`.toLowerCase().includes(f);
    const g = (rot, os) => (os.length ? h('optgroup', { label: rot }, os) : null), antes = sel.value;
    limpar(sel).append(g(L('Perguntas', 'Questions'), T.consultas.map((q, i) => [q, i]).filter(([q]) => !f || tx(q).toLowerCase().includes(f)).map(([q, i]) => h('option', { value: String(T.n + i) }, tx(q)))),
      Object.entries(JOGOS).map(([j, n]) => g(L(...n), T.textos.map((x, i) => [x, i]).filter(([x]) => x.j === j && ok(x)).map(([x, i]) => h('option', { value: String(i) }, tx(x.t))))));
    if ([...sel.options].some(o => o.value === antes)) sel.value = antes;
    if (!sel.options.length) limpar(saida).append(h('p', {}, L('Nenhum texto do acervo tem essa palavra. Tente outra.', 'No text in the collection has that word. Try another.'))); else procurar();
  }
  let pedido = 0;
  async function procurar() {
    if (!sel.options.length) return; const meu = ++pedido;
    let M; try { M = await matriz(lingua); } catch { if (meu === pedido) semRede(); return; } if (meu !== pedido) return;
    const i = +sel.value, v = vizinhos(M, i), alvo = i >= T.n ? { t: T.consultas[i - T.n] } : T.textos[i];
    limpar(saida).append(alvo ? h('p', { class: 'of-alvo' }, h('b', {}, tx(alvo.t)), alvo.d ? `: ${tx(alvo.d)}` : '') : null,
      h('ol', { class: 'of-lista' }, v.map(([d, j]) => { const x = T.textos[j]; return h('li', {}, h('span', { class: 'of-dist' }, traco(d), d.toFixed(3).replace('.', L(',', '.'))), h('span', {}, h('b', {}, tx(x.t)), ' ', h('small', {}, L(...JOGOS[x.j])), h('span', { class: 'of-def' }, tx(x.d)))); })),
      h('p', { class: 'small' }, L('Distância de cosseno: quanto menor, mais parecido para o modelo. O primeiro lugar sempre existe, mesmo quando nada no acervo responde.', 'Cosine distance: the smaller, the more alike to the model. There is always a first place, even when nothing in the collection answers.')));
  }
  const semRede = () => limpar(saida).append(h('p', {}, L('Os textos não baixaram. Confira a internet.', 'The texts didn\'t download. Check your connection.')), botao(t('tentarDeNovo'), 'vazado mini', abrir));
  async function abrir() { limpar(saida).append(h('p', {}, L('Baixando os textos…', 'Downloading the texts…'))); try { T = await comTextos(); } catch { semRede(); return; } listar(); }
  filtro.addEventListener('input', () => T && listar()); sel.addEventListener('change', procurar); abrir();
  return h('section', { class: 'of-mesa', 'aria-labelledby': 'of-1' }, h('h2', { id: 'of-1' }, L('Procurar por sentido', 'Search by meaning')),
    h('p', {}, L('Escolha uma pergunta ou um texto do acervo e veja os oito mais próximos. O modelo que vira texto em vetor não roda aqui, por isso só dá para procurar com o que já tem vetor.', 'Pick a question or a text from the collection and see the eight nearest. The model that turns text into vectors doesn\'t run here, so you can only search with what already has a vector.')),
    h('div', { class: 'of-campos' }, h('p', {}, h('label', { for: 'of-f' }, L('Filtrar a lista', 'Filter the list')), filtro), h('p', {}, h('label', { for: 'of-q' }, L('A consulta', 'The query')), sel), h('div', {}, h('span', { id: 'of-l', class: 'of-rot' }, L('Vetores feitos do texto em', 'Vectors made from the text in')), grupo)), saida);
}

// ---------- mesa 2: medir os métodos ----------
function mesaMetodos() {
  const lugar = h('div', {}); let atual = METODOS[0].id;
  const grupo = h('div', { class: 'of-metodos', role: 'group', 'aria-label': L('Método', 'Method') }, METODOS.map(m => h('button', { type: 'button', class: 'of-met', 'aria-pressed': String(m.id === atual), onclick: () => { atual = m.id; grupo.querySelectorAll('button').forEach((b, i) => b.setAttribute('aria-pressed', String(METODOS[i].id === atual))); montar(); } }, L(...m.nome))));
  const sobra = () => grupo.classList.toggle('tem-mais', grupo.scrollLeft + grupo.clientWidth < grupo.scrollWidth - 40);
  grupo.addEventListener('scroll', sobra); new ResizeObserver(sobra).observe(grupo);
  function montar() {
    const m = METODOS.find(x => x.id === atual), bx = botao(L('Baixar o caderno (CSV)', 'Download the notebook (CSV)'), 'vazado mini', () => { baixar(`starling-vec-${m.id}.csv`, new Blob(['\ufeff', b.csv()], { type: 'text/csv;charset=utf-8' })); anunciar(L('Caderno baixado.', 'Notebook downloaded.')); }); bx.disabled = true;
    const b = bancada({ livre: true, lab: m.id, campos: m.campos, colunas: m.colunas, graf: m.graf, aoRodar: () => { bx.disabled = false; } });
    b.recomecar.addEventListener('click', () => { bx.disabled = true; });
    limpar(lugar).append(b.el, h('p', { class: 'acoes' }, bx, b.recomecar));
  }
  montar();
  return h('section', { class: 'of-mesa', 'aria-labelledby': 'of-2' }, h('h2', { id: 'of-2' }, L('Medir os métodos', 'Measure the methods')), h('p', {}, L('As mesmas bancadas das missões, sem objetivo marcado. Mude uma coisa por vez, e o caderno guarda cada rodada.', 'The same benches as in the missions, with no goal set. Change one thing at a time, and the notebook keeps every run.')), grupo, lugar);
}

// ---------- mesa 3: os seus números em duas direções ----------
const EXEMPLO = 'nome;doce;acido;crocante;agua\nmaçã;6;4;8;7\npera;7;2;6;7\nlimão;1;10;2;8\nlaranja;6;6;2;8\nbanana;8;1;1;5\nmelancia;7;1;5;10\ncenoura;3;1;9;7\npepino;1;1;8;10\nbatata;1;0;6;6\ntomate;3;5;2;9\nuva;9;3;4;7\nabacaxi;7;7;4;8';
export function lerTabela(txt) {
  const ls = txt.replace(/^\ufeff/, '').split(/\r?\n/).filter(x => x.trim()); if (ls.length < 2) return { erro: 'linhas' };
  const sep = [';', '\t', ','].map(x => [ls[0].split(x).length, x]).sort((a, b) => b[0] - a[0])[0][1], corta = l => (l.match(new RegExp(`("([^"]|"")*"|[^${sep === '\t' ? '\\t' : sep}]*)(${sep === '\t' ? '\\t' : sep}|$)`, 'g')) || []).map(x => x.replace(new RegExp(`${sep === '\t' ? '\\t' : sep}$`), '').trim().replace(/^"|"$/g, '').replaceAll('""', '"')).slice(0, ls[0].split(sep).length);
  const num = x => { const v = sep === ',' ? x : x.replace(',', '.'); return v.trim() === '' ? NaN : Number(v); };
  let L_ = ls.map(corta); const temCab = L_[0].slice(1).every(x => Number.isNaN(num(x))), cab = temCab ? L_[0] : L_[0].map((_, i) => `c${i + 1}`); if (temCab) L_ = L_.slice(1);
  const cols = cab.map((_, i) => i).filter(i => L_.every(l => !Number.isNaN(num(l[i] ?? '')))); if (cols.length < 2) return { erro: 'colunas' };
  const rot = cab.findIndex((_, i) => !cols.includes(i)); if (L_.length < 3) return { erro: 'linhas' }; if (L_.length > 2000 || cols.length > 400) return { erro: 'grande' };
  return { nomes: L_.map((l, i) => (rot >= 0 ? l[rot] : `${i + 1}`)), cols: cols.map(i => cab[i]), X: L_.map(l => cols.map(i => num(l[i]))) };
}
function mesaTabela() {
  const area = h('textarea', { id: 'of-csv', rows: '6', spellcheck: 'false' }), arq = h('input', { type: 'file', id: 'of-arq', accept: '.csv,.txt,.tsv,text/csv', class: 'visualmente-oculto' }), saida = h('div', { class: 'of-res' }), padrao = h('input', { type: 'checkbox', id: 'of-pad' }); padrao.checked = true;
  arq.addEventListener('change', async () => { const f = arq.files[0]; if (!f) return; if (f.size > 5e6) { erro('grande'); return; } area.value = await f.text(); desenhar(); });
  const ERRO = { linhas: () => L('Preciso de pelo menos três linhas de dados, uma por item.', 'I need at least three rows of data, one per item.'), colunas: () => L('Preciso de pelo menos duas colunas só com números. Confira se há célula vazia ou texto no meio.', 'I need at least two columns with numbers only. Check for empty cells or text in between.'), grande: () => L('É muita coisa para esta mesa: até 2.000 linhas e 400 colunas.', 'That\'s too much for this table: up to 2,000 rows and 400 columns.') };
  const erro = e => { limpar(saida).append(h('p', { class: 'retorno aviso' }, ERRO[e]())); anunciar(ERRO[e]()); };
  function desenhar() {
    const D = lerTabela(area.value); if (D.erro) { erro(D.erro); return; }
    const n = D.X.length, d = D.cols.length, mu = D.cols.map((_, k) => D.X.reduce((a, l) => a + l[k], 0) / n), sd = D.cols.map((_, k) => Math.sqrt(D.X.reduce((a, l) => a + (l[k] - mu[k]) ** 2, 0) / n) || 1);
    const b = { n, d, X: Float32Array.from(D.X.flatMap(l => l.map((x, k) => (x - mu[k]) / (padrao.checked ? sd[k] : 1)))) }, V = componentes(b, 2), pr = Array.from({ length: n }, (_, i) => V.map(v => v.reduce((a, x, k) => a + x * b.X[i * d + k], 0)));
    const tot = b.X.reduce((a, x) => a + x * x, 0) || 1, fica = pr.reduce((a, p) => a + p[0] ** 2 + p[1] ** 2, 0) / tot, mx = Math.max(...pr.flat().map(Math.abs)) || 1, X = v => 320 + v / mx * 280, Y = v => 210 - v / mx * 180;
    let sel = 0; const quadro = h('div', { class: 'of-des' }), lista = h('div', {}), qual = h('select', { id: 'of-item' }, D.nomes.map((x, i) => h('option', { value: String(i) }, x)));
    function pintar() {
      const viz = Array.from({ length: n }, (_, j) => [l2(b.X, sel, b.X, j, d), j]).filter(x => x[1] !== sel).sort((a, c2) => a[0] - c2[0]).slice(0, 3), vz = new Set(viz.map(x => x[1])), svg = s('svg', { viewBox: '0 0 640 420', xmlns: 'http://www.w3.org/2000/svg', role: 'img', 'aria-label': L(`${n} itens em duas direções. ${D.nomes[sel]} está em destaque.`, `${n} items in two directions. ${D.nomes[sel]} is highlighted.`) },
        s('rect', { width: 640, height: 420, fill: '#fbf9f3' }), s('path', { d: 'M40 210H600M320 24V396', stroke: '#b9b2a4', 'stroke-width': 1.5 }), viz.map(([, j]) => s('path', { d: `M${X(pr[sel][0])} ${Y(pr[sel][1])}L${X(pr[j][0])} ${Y(pr[j][1])}`, stroke: '#b3261e', 'stroke-width': 1.6 })),
        pr.map((p, i) => [s('circle', { cx: X(p[0]), cy: Y(p[1]), r: i === sel ? 8 : vz.has(i) ? 6 : 4.5, fill: i === sel || vz.has(i) ? '#b3261e' : '#1e1c1e' }), n <= 40 || i === sel || vz.has(i) ? s('text', { x: X(p[0]) + (p[0] > mx * .7 ? -11 : 11), y: Y(p[1]) + 5, 'text-anchor': p[0] > mx * .7 ? 'end' : 'start', 'font-family': 'Figtree, sans-serif', 'font-size': 15, 'font-weight': i === sel ? 700 : 400, fill: '#1e1c1e' }, D.nomes[i].slice(0, 22)) : null]));
      limpar(quadro).append(svg); limpar(lista).append(h('p', {}, h('b', {}, L('Mais próximos em todas as colunas: ', 'Nearest across all columns: ')), viz.map(([x, j]) => `${D.nomes[j]} (${x.toFixed(2).replace('.', L(',', '.'))})`).join(' · ')));
    }
    qual.addEventListener('change', () => { sel = +qual.value; pintar(); }); pintar();
    const png = botao(L('Baixar o desenho (PNG)', 'Download the drawing (PNG)'), 'vazado mini', async () => { const img = new Image(), u = `data:image/svg+xml;charset=utf-8,${encodeURIComponent(new XMLSerializer().serializeToString(quadro.querySelector('svg')))}`; img.width = 1280; img.height = 840; img.src = u; await img.decode(); const cv = h('canvas', { width: 1280, height: 840 }); cv.getContext('2d').drawImage(img, 0, 0, 1280, 840); cv.toBlob(x => baixar('starling-vec-desenho.png', x), 'image/png'); });
    const dim = n >= 30 && d > 2 ? duasVizinhas(b, Array.from({ length: Math.min(n, 600) }, (_, i) => i)) : null;
    limpar(saida).append(h('p', { class: 'of-item' }, h('label', { for: 'of-item' }, L('Quem olhar', 'Who to look at')), qual), quadro, lista,
      h('p', { class: 'small' }, L(`O desenho guarda ${(fica * 100).toFixed(0)}% da variação das ${d} colunas. ${fica < .6 ? 'É pouco: quem parece vizinho aqui pode não ser.' : 'As distâncias das vizinhas usam todas as colunas, não o desenho.'}`, `The drawing keeps ${(fica * 100).toFixed(0)}% of the variation in the ${d} columns. ${fica < .6 ? 'That\'s little: things that look close here may not be.' : 'The neighbours\' distances use every column, not the drawing.'}`), Number.isFinite(dim) ? L(` Pelas duas vizinhas mais próximas, o bando parece usar ${dim.toFixed(1).replace('.', ',')} direções.`, ` Going by the two nearest neighbours, the flock seems to use ${dim.toFixed(1)} directions.`) : ''), h('p', { class: 'acoes' }, png));
    anunciar(L('Desenho pronto.', 'Drawing ready.'));
  }
  const exemplo = getLang() === 'en' ? EXEMPLO.replace('nome;doce;acido;crocante;agua', 'name;sweet;sour;crunchy;watery').replace('maçã', 'apple').replace('pera', 'pear').replace('limão', 'lemon').replace('laranja', 'orange').replace('melancia', 'watermelon').replace('cenoura', 'carrot').replace('pepino', 'cucumber').replace('batata', 'potato').replace('tomate', 'tomato').replace('uva', 'grape').replace('abacaxi', 'pineapple') : EXEMPLO;
  return h('section', { class: 'of-mesa', 'aria-labelledby': 'of-3' }, h('h2', { id: 'of-3' }, L('Desenhar os seus números', 'Draw your own numbers')),
    h('p', {}, L('Cole uma tabela ou escolha um arquivo CSV: uma linha por item, o nome e as colunas com números. O arquivo não sai do seu aparelho.', 'Paste a table or choose a CSV file: one row per item, the name and the number columns. The file never leaves your device.')),
    h('p', { class: 'of-area' }, h('label', { for: 'of-csv' }, L('A tabela', 'The table')), area),
    h('p', { class: 'of-pad' }, padrao, h('label', { for: 'of-pad' }, L('Dar o mesmo peso a todas as colunas', 'Give every column the same weight'))),
    h('div', { class: 'acoes' }, botao(L('Desenhar', 'Draw'), 'tinta', desenhar), h('span', { class: 'of-arq' }, arq, h('label', { for: 'of-arq', class: 'btn vazado' }, L('Escolher arquivo', 'Choose a file'))), botao(L('Usar o exemplo das frutas', 'Use the fruit example'), 'vazado', () => { area.value = exemplo; desenhar(); })), saida);
}

export function telaOficina(raiz) {
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel oficina' }, h('h1', { tabindex: '-1' }, t('oficina')),
    h('p', { class: 'lead' }, L('Três mesas sem missão e sem nota. Mexa, erre e leve o resultado com você.', 'Three tables with no mission and no score. Play, get it wrong and take the results with you.')), mesaBusca(), mesaMetodos(), mesaTabela()), rodape()));
  raiz.querySelector('h1').focus();
}
