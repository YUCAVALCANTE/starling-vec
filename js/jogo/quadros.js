// Starling.vec: os quadros da mesa. Código, saída e o varal de provas, para ler; e os quatro exercícios próprios do jogo:
//   ceu      medir distâncias no papel, uma ave por vez (js/jogo/ceu.js): cada medida é um traço
//   bancada  escolher a configuração de um método, rodar com dados de verdade e ler o caderno (js/jogo/bancada.js)
//   cacar    marcar no código as linhas que respondem à pergunta
//   codigo   escrever Python que roda no navegador (Pyodide com NumPy), contra cada caso do exercício
// Nada depende só de cor: prova tem ✓ ou ✕ e a palavra.
import { t, tx, L } from './i18n.js';
import { h, rico, limpar, anunciar } from './ui.js';
import { trecho, colorir, criarEditor } from './editor.js';
import { preparar, rodar, parar } from './python.js';

let serie = 0;
const oculto = s => h('span', { class: 'visualmente-oculto' }, s);
const LING = a => (/\.sql$/.test(a) ? 'SQL' : 'Python');
export const quadroSaida = (txt, titulo) => h('div', { class: 'quadro q-saida' }, h('p', { class: 'q-tit' }, titulo ? tx(titulo) : L('Saída', 'Output')), h('pre', { class: 'saida', tabindex: '0', role: 'region', 'aria-label': L('Saída do programa', 'Program output') }, tx(txt)));
export const quadroCodigo = c => h('figure', { class: 'quadro q-codigo' }, h('figcaption', {}, h('code', {}, tx(c.arquivo))), trecho(tx(c.codigo), L(`${LING(tx(c.arquivo))}: ${tx(c.arquivo)}`, `${LING(tx(c.arquivo))}: ${tx(c.arquivo)}`), LING(tx(c.arquivo))));
const varal = (itens, titulo) => h('div', { class: 'quadro q-varal' }, h('p', { class: 'q-tit' }, titulo || L('As provas', 'The checks')), h('ul', { class: 'varal' }, itens.map(([x, ok, extra]) => h('li', { class: ok ? 'passou' : 'nao' }, h('span', { class: 'vr-m', 'aria-hidden': 'true' }, ok ? '✓' : '✕'), h('span', {}, oculto(ok ? L('Certo: ', 'OK: ') : L('Problema: ', 'Problem: ')), rico(x, 'span'), extra ? h('small', {}, extra) : null)))));

// ---------- caçar no código ----------
export function cacar(ex) {
  const n = ++serie, caixas = {}, arq = tx(ex.arquivo), certo = new Set(ex.alvos);
  const lista = h('div', { class: 'df df-cacar', role: 'group', 'aria-label': L(`Linhas de ${arq}: marque`, `Lines of ${arq}: mark`) }, ex.linhas.map((o, i) => {
    const l = tx(o), corpo = h('code', {}, colorir(l || ' ', LING(arq)));
    if (!l.trim()) return h('div', { class: 'df-l' }, h('span', { class: 'df-c' }), corpo);
    const id = `dl${n}-${i}`, c = h('input', { type: 'checkbox', id, onchange: () => lista.querySelectorAll('.certa,.errada').forEach(x => x.classList.remove('certa', 'errada')) }); caixas[i] = c;
    return h('div', { class: 'df-l df-m' }, h('span', { class: 'df-c' }, c), h('label', { for: id }, corpo));
  }));
  return {
    el: h('div', { class: 'cacar' }, h('p', { class: 'instrucao' }, ex.alvos.length === 1 ? L('Marque uma linha.', 'Mark one line.') : L(`Marque ${ex.alvos.length} linhas.`, `Mark ${ex.alvos.length} lines.`)), h('figure', { class: 'quadro q-codigo' }, h('figcaption', {}, h('code', {}, arq)), lista)),
    focar: () => Object.values(caixas)[0],
    conferir() {
      const m = Object.keys(caixas).map(Number).filter(i => caixas[i].checked); if (!m.length) return { vazio: L('Marque pelo menos uma linha.', 'Mark at least one line.') };
      const sobra = m.filter(i => !certo.has(i)), falta = ex.alvos.filter(i => !caixas[i].checked);
      m.forEach(i => caixas[i].closest('.df-l').classList.add(certo.has(i) ? 'certa' : 'errada'));
      if (!sobra.length && !falta.length) return { ok: true, detalhe: 'linhas' };
      return { ok: false, quase: sobra.length + falta.length === 1, porque: sobra.length ? ex.porques?.[sobra[0]] : null, detalhe: `sobra ${sobra.length} falta ${falta.length}`,
        msg: [sobra.length ? L(`${sobra.length === 1 ? 'Uma linha marcada não é' : `${sobra.length} linhas marcadas não são`} o que se procura (com ✕).`, `${sobra.length === 1 ? 'One marked line isn\'t' : `${sobra.length} marked lines aren't`} what you're after (with ✕).`) : '', falta.length ? L(`Falta marcar ${falta.length}.`, `${falta.length} still to mark.`) : ''].join(' ').trim() };
    },
    travar() { Object.values(caixas).forEach(c => { c.disabled = true; }); },
  };
}

// ---------- Python ----------
const ERROS = {
  SyntaxError: () => L('O Python não conseguiu ler esta linha. Confira os dois-pontos, os parênteses e as aspas.', 'Python couldn\'t read this line. Check colons, parentheses and quotes.'),
  IndentationError: () => L('O recuo está fora do lugar. Dentro de uma função, tudo começa quatro espaços à direita.', 'The indentation is off. Inside a function, everything starts four spaces to the right.'),
  NameError: () => L('Este nome não existe. Pode ser erro de digitação.', 'This name doesn\'t exist. It may be a typo.'),
  TypeError: () => L('Um valor tem o tipo errado, ou a função recebeu argumentos demais ou de menos.', 'A value has the wrong type, or the function got too many or too few arguments.'),
  ValueError: () => L('O NumPy recebeu formas que não combinam, ou um valor que não serve. Confira as dimensões e o eixo (axis).', 'NumPy got shapes that don\'t match, or a value it can\'t use. Check the dimensions and the axis.'),
  IndexError: () => L('Pediu uma posição que não existe na lista.', 'Asked for a position that isn\'t in the list.'),
  ZeroDivisionError: () => L('Alguém dividiu por zero.', 'Something was divided by zero.'),
  MuitaSaida: () => L('O programa escreveu texto demais. Procure um laço que não termina.', 'The program printed too much. Look for a loop that never ends.'),
};
const lugar = r => (r.arq === 'seu_codigo.py' && r.linha ? L(`linha ${r.linha} do seu código`, `line ${r.linha} of your code`) : '');
function detalhe(r, espera) {
  if (r.estado === 'semteste') return L('Nenhuma função de teste encontrada. O nome precisa começar com test_.', 'No test function found. The name must start with test_.');
  if (r.estado === 'passou') return espera === 'falha' ? L('O seu teste passou aqui, então não pega este defeito.', 'Your test passed here, so it doesn\'t catch this defect.') : '';
  if (r.estado === 'falhou') return `${lugar(r) ? `${lugar(r)}: ` : ''}${r.codigo || ''}${r.deu != null ? L(` → deu ${r.deu}`, ` → got ${r.deu}`) : ''}`;
  return `${r.tipo}${lugar(r) ? `, ${lugar(r)}` : ''}: ${ERROS[r.tipo]?.() || r.msg}`;
}
export function codigo(ex) {
  let ult = null, rodando = false, falhas = 0;
  const painel = h('div', { class: 'cd-painel' }), estado = h('p', { class: 'cd-estado', role: 'status' });
  const ed = criarEditor({ codigo: tx(ex.inicial), rotulo: L(`Editor de Python: ${tx(ex.arquivo)}`, `Python editor: ${tx(ex.arquivo)}`), aoMudar: () => { if (ult) { painel.classList.add('velha'); ult = null; } } });
  const bRodar = h('button', { type: 'button', class: 'btn azul cd-rodar', onclick: () => (rodando ? parar() : executa()) }, L('Rodar', 'Run'));
  function espera(txt, extra) { limpar(estado).append(txt, extra || ''); }
  async function executa() {
    if (rodando) return null;
    rodando = true; bRodar.textContent = L('Parar', 'Stop');
    const lento = setTimeout(() => espera(L('Baixando o Python (uns 10 MB, só na primeira vez)…', 'Downloading Python (about 10 MB, first time only)…')), 700);
    const texto = ed.valor; // se a pessoa mexer enquanto roda, este resultado já nasce velho
    const r = await rodar({ codigo: texto, casos: ex.casos.map(c => ({ antes: tx(c.antes), depois: tx(c.depois), espera: c.espera })) }, () => { clearTimeout(lento); espera(L('Rodando…', 'Running…')); });
    clearTimeout(lento); rodando = false; bRodar.textContent = L('Rodar', 'Run'); painel.classList.remove('velha');
    if (r.semPython) {
      falhas++; ult = { semPython: true }; limpar(painel);
      limpar(estado).append(h('b', {}, L('O Python não abriu. ', 'Python didn\'t open. ')), L('Ele vem da internet, e a conexão pode ter caído. O seu código continua aqui.', 'It comes from the internet, and the connection may have dropped. Your code is still here.'), ' ',
        h('button', { type: 'button', class: 'btn vazado mini', onclick: executa }, t('tentarDeNovo')));
      anunciar(estado.textContent); return ult;
    }
    if (r.erro) { ult = { ok: false, tempo: r.erro.tipo }; limpar(painel); espera(r.erro.tipo === 'Parado' ? L('Parado.', 'Stopped.') : L('Passou de 8 segundos sem terminar. Procure um laço que não acaba.', 'It ran for over 8 seconds without finishing. Look for a loop that never ends.')); anunciar(estado.textContent); return ult; }
    espera(''); ult = r;
    limpar(painel).append(varal(r.casos.map((c, i) => [ex.casos[i].nome, c.ok, c.ok ? (ex.casos[i].espera === 'falha' && c.estado === 'falhou' ? detalhe({ ...c, estado: 'falhou' }) : '') : detalhe(c, ex.casos[i].espera)])), r.saida ? quadroSaida(r.saida) : '');
    anunciar(L(`${r.casos.filter(c => c.ok).length} de ${r.casos.length} certos`, `${r.casos.filter(c => c.ok).length} of ${r.casos.length} right`));
    if (ed.valor !== texto) { ult = null; painel.classList.add('velha'); }
    return r;
  }
  preparar();
  return {
    el: h('div', { class: 'cd' }, ex.fixo ? quadroCodigo({ arquivo: ex.fixo.arquivo, codigo: ex.fixo.codigo }) : null, h('div', { class: 'quadro q-editor' }, h('p', { class: 'q-tit' }, h('code', {}, tx(ex.arquivo)), h('small', {}, L('você escreve aqui', 'you write here'))), ed.el, h('div', { class: 'cd-pe' }, bRodar, estado)), painel),
    focar: () => ed.area, valores: () => ed.valor,
    escrever(v) { if (ed.area.readOnly) return; ed.valor = v; ult = null; limpar(painel); espera(''); },
    recomecar: h('button', { type: 'button', class: 'btn vazado', onclick: () => { if (!ed.area.readOnly) { ed.valor = tx(ex.inicial); limpar(painel); espera(''); } } }, L('Recomeçar', 'Start over')),
    async conferir() {
      let r = ult?.casos ? ult : await executa();
      while (r?.casos && !ult) r = await executa(); // mexeram no código durante a execução: vale o que está escrito agora
      if (!r) return { vazio: L('Espere o Python terminar.', 'Wait for Python to finish.') };
      if (r.semPython) return { vazio: L('O Python não abriu, então não dá para conferir agora. Tente de novo ou siga sem rodar.', 'Python didn\'t open, so it can\'t be checked now. Try again or go on without running it.'), semPython: true };
      if (r.tempo) return { ok: false, msg: L('O código não terminou de rodar.', 'The code didn\'t finish running.'), detalhe: 'tempo' };
      if (r.ok) return { ok: true, detalhe: 'python' };
      const i = r.casos.findIndex(c => !c.ok), er = r.casos.filter(c => !c.ok).length;
      return { ok: false, quase: er === 1 && r.casos.length > 2, porque: r.casos[i].estado === 'erro' && r.casos[i].arq === 'seu_codigo.py' ? null : ex.casos[i].porque, msg: L(`${er} de ${r.casos.length} provas com ✕. Veja a lista logo acima.`, `${er} of ${r.casos.length} checks with ✕. See the list just above.`), detalhe: `casos ${er}` };
    },
    travar() { ed.travar(); bRodar.disabled = true; },
  };
}
