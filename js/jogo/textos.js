// Starling.vec: baixa os textos reais e os vetores deles (uns 650 KB), só quando uma bancada precisa.
import { porTextos, porAssuntos, temTextos } from './vetores.js';
let espera = null; export let TEXTOS = null;
export function comTextos() {
  if (temTextos()) return Promise.resolve(TEXTOS);
  return espera = espera || (async () => {
    const [a, b] = await Promise.all(['conteudo/textos.json?v=1', 'conteudo/vetores.bin?v=1'].map(async u => { const r = await fetch(u); if (!r.ok) throw new Error(`${u}: ${r.status}`); return r; }));
    const T = await a.json(); porTextos(await b.arrayBuffer(), { ...T, consultas: T.consultas.length }); porAssuntos(T.textos.map(x => x.j), T.consultas.map(q => !!q.nova)); return TEXTOS = T;
  })().catch(e => { espera = null; throw e; });
}
