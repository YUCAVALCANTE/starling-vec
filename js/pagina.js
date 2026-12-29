// Starling.vec: idioma das páginas de leitura (ementa, aulas e 404) e a pergunta da ementa.
import { idiomaInicial, setLang, getLang, L } from './jogo/i18n.js';
const prova = document.querySelector('[data-prova]');
// a pergunta da capa da ementa: escolher uma linha do código e ver por que
function pintarProva() {
  if (!prova) return;
  const v = prova.querySelector('input:checked')?.value;
  prova.querySelectorAll('.toque').forEach(p => { p.hidden = !!v || p.dataset.l !== getLang(); });
  prova.querySelectorAll('[data-porque]').forEach(p => { p.hidden = p.dataset.porque !== v || p.dataset.l !== getLang(); });
}
const TITULO = document.title;
function pintar() {
  const l = getLang(); document.documentElement.lang = l === 'en' ? 'en' : 'pt-BR';
  document.querySelectorAll('[data-l]').forEach(el => { el.hidden = el.dataset.l !== l; });
  document.querySelectorAll('[data-lang]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
  // em português fica o título completo da página (é o que a busca mostra); em inglês, o do topo da página
  const h = document.querySelector('h1'); document.title = l === 'pt' || !h ? TITULO : `${[...h.querySelectorAll(`[data-l=${l}]`)].map(x => x.textContent).join(' ')} · Starling.vec`;
  pintarProva();
}
setLang(idiomaInicial());
document.querySelectorAll('[data-lang]').forEach(b => b.addEventListener('click', () => { setLang(b.dataset.lang, true); pintar(); }));
prova?.addEventListener('change', pintarProva);
pintar();
