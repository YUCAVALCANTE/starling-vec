// Starling.vec: uma missão inteira em tela focada.
// Abertura (o caso e a ideia) → etapas → situação nova (transferência) → regra para o caderno → resultado e próxima missão.
import { quadroCodigo } from './quadros.js';
import { aindaFechada } from './cuidados.js';
import { t, tx, L, nomeMundo } from './i18n.js';
import { h, rico, ricoBlocos, fala, anunciar, limpar, cena, bicho } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { montarExercicio, contexto } from './exercicios.js';
import { guia } from './mascote.js';
import { som, vozDoBicho } from './sons.js';
import { ev } from './metricas.js';
import { dominio, liberada } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

const XP_ETAPA = 10, XP_TRANSF = 20, XP_MISSAO = 25;
const FALAS_OK = [
  () => L('Isso. E você sabe dizer por quê, que é a parte que conta.', 'That\'s it. And you can say why, which is the part that counts.'),
  () => L('Boa! Um traço só, no lugar certo.', 'Nice! One stroke, in the right place.'),
  () => L('Vale para qualquer banco vetorial, não só para este.', 'It holds for any vector database, not just this one.'),
];

// Nas perguntas de resposta pronta, chutar até acertar não dá a marca máxima. Onde se monta, roda ou escreve, tentar faz parte e não conta.
const RESPOSTA = ['escolha', 'multipla', 'classificar', 'ordenar', 'numero'];

export function telaMissao(C, raiz, id) {
  const mi = C.missoes[id];
  if (!mi || !liberada(C, id)) { if (mi) aindaFechada(); location.replace('#/'); return; }
  const mundo = C.mundos[mi.mundo - 1], nn = String(mundo.numero).padStart(2, '0');
  const reg = E.missao(id);
  const passos = ['abertura', ...mi.etapas.map((_, i) => i), 'transf', 'regra'], total = passos.length;
  let passo = Math.min(reg.passo || 0, total - 1), xpGanho = 0;
  const retomou = passo > 0, ganhasAntes = idsGanhas(C, E.estado());
  const F = abrirFoco(raiz, { fechar: `#/mundo/${mundo.numero}` });
  const G = guia(limpar, rico), dizer = G.dizer, reagir = G.reagir;
  const palavras = mi.termos?.length ? h('details', { class: 'palavras' }, h('summary', {}, t('termos')), h('dl', {}, mi.termos.map(x => h('div', {}, h('dt', {}, tx(x.t)), h('dd', {}, rico(x.d, 'span')))))) : null;
  F.lado.append(G.el, palavras || '');
  const largo = () => matchMedia('(min-width: 1021px)').matches;
  ev('licao_inicio', { licao: id });

  const kicker = extra => h('p', { class: 'kicker' }, `${t('mundo', { n: nn })} · ${nomeMundo(mundo.numero)} · ${extra || tx(mi.titulo)}${mi.desafio ? ` · ${t('desafioAto')}` : ''}`);
  const botao = (rot, cls, fn) => h('button', { type: 'button', class: `btn ${cls}`, onclick: fn }, rot);
  const focarTitulo = () => { F.corpo.querySelector('h1')?.focus({ preventScroll: true }); scrollTo({ top: 0 }); };
  const mostrar = el => el.scrollIntoView({ block: 'nearest', behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth' });

  function ir(n) {
    passo = n; E.salvarPasso(id, Math.min(passo, total - 1));
    F.progresso(passo / total, { atual: passo + 1, total }); som.pagina();
    const p = passos[passo];
    F.pedirConfirmacao(p !== 'abertura');
    if (palavras) palavras.open = p === 'abertura' || largo();
    if (p === 'abertura') abertura(); else if (p === 'transf') exercicio(mi.transf, true); else if (p === 'regra') regra(); else exercicio(mi.etapas[p], false, p);
  }

  function abertura() {
    limpar(F.corpo).append(h('div', { class: 'cena-topo' }, cena(mundo.numero, 'pronto')), kicker(L(`missão ${mundo.missoes.indexOf(id) + 1}`, `mission ${mundo.missoes.indexOf(id) + 1}`)), h('h1', { tabindex: '-1' }, tx(mi.titulo)),
      fala(mi.quem, rico(mi.abertura)), mi.aparte ? fala(mi.aparte.quem, rico(mi.aparte.texto)) : null,
      h('section', { class: 'ideia' }, h('h2', {}, t('ideia')), ricoBlocos(mi.ideia)));
    dizer(retomou ? t('retomando') : L('Leia o caso com calma. Quando quiser, comece.', 'Read the case at your own pace. Start when you like.'));
    limpar(F.botoes).append(botao(t('comecarMissao'), 'tinta', () => ir(1)));
    focarTitulo();
  }

  function exercicio(ex, transf, indice) {
    const x = montarExercicio(ex), lab = ['bancada', 'ceu', 'codigo'].includes(ex.tipo);
    const retorno = h('div', { class: 'retorno', hidden: true });
    let chutes = 0, pista = 0, demo = false, resolvido = false, certeza = null;
    const n = ex.pistas.length;
    const certezaEl = lab ? null : h('fieldset', { class: 'certeza', hidden: true }, h('legend', {}, t('certeza')),
      [1, 2, 3].map(k => { const i = `cz-${k}`; return h('label', { for: i, class: 'cz' }, h('input', { type: 'radio', name: 'certeza', id: i, value: String(k), class: 'visualmente-oculto', onchange: () => { certeza = k; } }), h('span', {}, t(`certeza${k}`))); }));
    limpar(F.corpo).append(kicker(transf ? t('casoNovo') : null), rico(ex.enunciado, 'h1', { tabindex: '-1' }), transf ? h('p', { class: 'sub' }, t('casoNovoTx')) : null,
      ex.apoio ? rico(ex.apoio, 'p', { class: 'apoio' }) : null, (ex.contexto || []).map(contexto), x.el,
      certezaEl, retorno);
    // a pergunta de certeza só aparece depois que a pessoa mexe na resposta (uma coisa de cada vez)
    if (certezaEl) ['change', 'input', 'click'].forEach(e => x.el.addEventListener(e, () => { if (!resolvido) certezaEl.hidden = false; }));
    reagir(null);
    dizer(transf ? L('Situação nova, mesma ideia. Você consegue.', 'New situation, same idea. You can do it.') : ex.tipo === 'codigo' ? L('O Python aqui é de verdade. Rode quantas vezes quiser.', 'The Python here is real. Run it as many times as you like.') : ex.tipo === 'bancada' ? L('Preveja, rode e leia o caderno. Pode rodar quantas vezes quiser.', 'Predict, run and read the notebook. Run it as many times as you like.')
      : ex.tipo === 'ceu' ? L('Cada medida é um traço. Olhe antes de gastar tinta.', 'Every measurement is a stroke. Look before you spend ink.')
      : ex.tipo === 'numero' ? L('Pode fazer a conta no canto do papel.', 'Feel free to do the sum in a corner of the paper.') : L('Sem pressa. Dá para tentar de novo.', 'No rush. You can try again.'));

    // o raciocínio pronto; onde se escreve código, com a solução inteira, para ninguém ficar preso
    const pronto = () => [ricoBlocos(ex.explica), ex.tipo === 'codigo' ? [quadroCodigo({ arquivo: ex.arquivo, codigo: ex.solucao }), h('p', {}, L('É a solução inteira. Leia linha por linha, leve para o editor e rode.', 'This is the whole solution. Read it line by line, take it to the editor and run it.'))] : null];
    const copiar = () => (ex.tipo === 'codigo' ? h('p', {}, botao(L('Copiar para o editor', 'Copy to the editor'), 'tinta mini', () => { x.escrever(tx(ex.solucao)); anunciar(L('A solução está no editor.', 'The solution is in the editor.')); x.focar().focus(); })) : null);
    const rotDica = () => (pista < n ? `${t('pedirDica')} ${pista + 1}/${n + 1}` : t('exemplo'));
    const dica = k => h('div', { class: 'retorno-dica' }, h('b', {}, L(`Dica ${k + 1}: `, `Hint ${k + 1}: `)), rico(ex.pistas[k], 'span'));
    const caixaDicas = h('div', { class: 'dicas', role: 'status' }); retorno.before(caixaDicas);
    const bDica = botao(rotDica(), 'vazado', () => {
      if (pista < n) { caixaDicas.append(dica(pista)); pista++; bDica.textContent = rotDica(); }
      else { demo = true; caixaDicas.append(h('div', { class: 'raciocinio' }, h('p', { class: 'rac-tit' }, t('exemplo')), pronto(), copiar())); bDica.disabled = true; }
      mostrar(caixaDicas.lastElementChild);
    });
    const bVer = botao(t('verificar'), 'tinta', conferir);
    limpar(F.botoes).append(bDica, lab ? x.recomecar : null, bVer);
    focarTitulo();

    // sem internet o exercício de Python não prende ninguém: dá para ler o raciocínio e seguir, como quem viu o exemplo
    const semPython = () => h('p', {}, botao(L('Seguir sem rodar', 'Go on without running it'), 'vazado mini', () => { demo = true; E.registrarEtapa(id, indice, { pista, demo, transf }); x.travar(); resolvido = true;
      retorno.className = 'retorno aviso'; limpar(retorno).append(h('p', { class: 'retorno-tit' }, t('exemplo')), pronto()); limpar(F.botoes).append(botao(t('seguir'), 'tinta', () => ir(passo + 1))); mostrar(retorno); }));
    let conferindo = false;
    async function conferir() {
      if (resolvido || conferindo) return;
      conferindo = true; bVer.disabled = true;
      const r = await x.conferir(); conferindo = false; bVer.disabled = false;
      if (!retorno.isConnected) return; // a pessoa saiu enquanto o Python rodava
      retorno.hidden = false;
      if (r.vazio) { limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.vazio)); retorno.className = 'retorno aviso'; if (r.semPython) retorno.append(semPython()); anunciar(r.vazio); mostrar(retorno); return; }
      ev('resposta', { licao: id, exercicio: `${id}.${transf ? 'T' : indice + 1}`, acertou: !!r.ok, detalhe: r.detalhe });
      if (certeza) E.registrarPrevisao(id, transf ? 'transf' : indice, { certeza, acertou: !!r.ok });
      if (r.ok) {
        resolvido = true; x.travar();
        if (certezaEl) { if (certeza) certezaEl.querySelectorAll('input').forEach(i => { i.disabled = true; }); else certezaEl.hidden = true; }
        const primeira = transf ? !reg.transf : !reg.etapas[indice];
        E.registrarEtapa(id, indice, { pista, demo, transf, erro: chutes });
        if (primeira) { const g = (transf ? XP_TRANSF : XP_ETAPA) / (demo ? 2 : 1); xpGanho += g; E.ganharXp(g); }
        retorno.className = 'retorno ok';
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, t('certo')), certeza === 3 ? h('p', { class: 'calibra' }, t('calibrou')) : null, r.porque ? rico(r.porque) : null, ricoBlocos(ex.explica));
        dizer(FALAS_OK[((Number(indice) || 0) + (transf ? 2 : 0)) % 3]()); reagir('feliz'); som.certo();
        limpar(F.botoes).append(botao(t('seguir'), 'tinta', () => ir(passo + 1)));
        F.botoes.querySelector('button').focus({ preventScroll: true });
      } else {
        if (RESPOSTA.includes(ex.tipo)) chutes++;
        E.registrarErro(id, r.detalhe || '');
        retorno.className = 'retorno nao';
        const dar = pista === 0;
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.quase ? t('quase') : t('ainda')), certeza === 3 ? h('p', { class: 'calibra' }, t('surpresa')) : null,
          r.porque ? rico(r.porque) : null, r.msg ? h('p', {}, r.msg) : null, dar ? dica(0) : null);
        if (dar) { pista = 1; bDica.textContent = rotDica(); }
        dizer(L('Tinta não apaga, mas papel tem de sobra. Leia o motivo e tente outra vez.', 'Ink can\'t be erased, but there\'s plenty of paper. Read the reason and try again.')); reagir('preocupa'); som.erro();
      }
      mostrar(retorno); anunciar(retorno.textContent);
    }
  }

  function regra() {
    limpar(F.corpo).append(kicker(), h('h1', { tabindex: '-1' }, t('regraDiario')), h('div', { class: 'regra-cartao' }, h('p', { class: 'rc-tit' }, tx(mi.titulo)), rico(mi.regra, 'p', { class: 'rc-regra' })));
    dizer(L('Esta vai para o caderno. Serve para o seu banco também.', 'This one goes in the notebook. It works for your own database too.')); reagir('feliz');
    limpar(F.botoes).append(botao(L('Anotar e concluir', 'Write it down and finish'), 'tinta', concluir));
    focarTitulo();
  }

  function concluir() {
    const primeira = !E.estado().missoes[id]?.concluida;
    E.concluirMissao(id); F.pedirConfirmacao(false);
    if (primeira) { xpGanho += XP_MISSAO; E.ganharXp(XP_MISSAO); }
    ev('licao_fim', { licao: id });
    F.progresso(1, { atual: total, total, fim: true }); som.fim();
    setTimeout(() => { if (F.corpo.isConnected && F.corpo.querySelector('.fim')) vozDoBicho(); }, 2100); // depois da música, o bicho comemora
    const d = dominio(C, id), novas = novasDesde(C, E.estado(), ganhasAntes);
    const prox = C.ordem[C.ordem.indexOf(id) + 1], feitas = mundo.missoes.filter(m => E.estado().missoes[m]?.concluida).length;
    const pronto = feitas === mundo.missoes.length, falta = mundo.missoes.length - feitas;
    const quem = mi.quem === 'starling' ? ['tico', 'garca'][mundo.numero % 2] : mi.quem;
    limpar(F.corpo).append(h('div', { class: 'fim' },
      h('figure', { class: 'fim-cena', 'aria-hidden': 'true' }, cena(mundo.numero, pronto ? 'pronto' : 'traco'), bicho(quem, 'fim-bicho'), h('span', { class: 'pingos' }, Array.from({ length: 14 }, () => h('i')))),
      kicker(), h('h1', { tabindex: '-1' }, pronto ? L(`${nomeMundo(mundo.numero)} está em tinta cheia!`, `${nomeMundo(mundo.numero)} is in full ink!`) : t('fimTitulo')),
      h('p', { class: 'fim-xp' }, xpGanho ? t('fimXp', { n: xpGanho }) : L('Sem XP novo: esta você já tinha feito.', 'No new XP: you had done this one before.')), avisoNovas(novas),
      h('p', {}, pronto ? L('As três missões estão feitas e esta cena está pintada no rolo.', 'All three missions are done and this scene is painted on the scroll.') : L(`${falta === 1 ? 'Falta uma missão' : `Faltam ${falta} missões`} para pintar esta cena.`, `${falta} more mission${falta > 1 ? 's' : ''} until this scene is painted.`)),
      h('div', { class: `marca-missao d${d}` }, h('b', {}, t('fimNivel', { n: t(`nivel${d}`) })), h('p', {}, t(`nivelExp${d}`)))));
    if (palavras) palavras.open = false;
    dizer(prox ? L(`A próxima: “${tx(C.missoes[prox].titulo)}”`, `Up next: “${tx(C.missoes[prox].titulo)}”`) : L('O rolo inteiro está pintado. Falta o projeto final!', 'The whole scroll is painted. Only the final project is left!')); reagir('feliz');
    limpar(F.botoes).append(botao(t('paraEstante'), 'vazado', () => { location.hash = '#/'; }),
      prox ? botao(t('proxima'), 'tinta', () => { location.hash = `#/missao/${prox}`; }) : C.projeto ? botao(t('projeto'), 'tinta', () => { location.hash = '#/projeto'; }) : null);
    focarTitulo(); anunciar(`${t('fimTitulo')}. ${xpGanho ? t('fimXp', { n: xpGanho }) : ''}`);
  }
  ir(passo);
}
