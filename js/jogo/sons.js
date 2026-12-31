// Starling.vec: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Muitas notas que voam juntas ou se espalham.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

const vezes = (n, f) => { for (let i = 0; i < n; i++) f(i); };
const mesa = (a, saida) => {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  return { tom, sopro, a, saida };
};
const VOLUME = {certo: 0.52, erro: 0.49, pagina: 0.72, fim: 0.27, bicho: 0.37};
const SONS = {
  pagina: ({ sopro }, t) => { vezes(12, i => sopro(t + i * .02, .03, .4 * Math.sin(Math.PI * (i + 1) / 13), 1100 + (i * 331) % 900, { q: 1 })); return .28; },
  certo: ({ tom }, t) => { vezes(12, i => tom(880 * 2 ** (((i * 7) % 24 - 12) / 12), t + i * .012, .75, .06, 'sine', { meio: 880 * (1 + (i % 3 - 1) * .004), ate: 880, ataque: .02 })); tom(1319, t + .32, .6, .14); return 1; },
  erro: ({ tom }, t) => { vezes(12, i => tom(587, t + i * .008, .6, .08, 'sine', { ate: 587 * 2 ** (((i * 7) % 24 - 14) / 12), ataque: .015 })); return .65; },
  fim: ({ tom }, t) => { vezes(28, i => tom(500 + (i * 397) % 1900, t + i * .03, .5, .07, 'sine', { ate: [587, 740, 880, 1175][i % 4], ataque: .02 })); [587, 740, 880, 1175, 1760].forEach(f => tom(f, t + .95, 1.3, .13, 'sine', { ataque: .08 })); return 2.3; },
  bicho: ({ tom, sopro }, t) => { tom(2600, t, .5, .3, 'sine', { meio: 4200, ate: 1700, ataque: .05 }); vezes(11, i => { sopro(t + .58 + i * .034, .01, .6, 3600, { q: 2, ataque: .001 }); }); vezes(5, i => tom(3300 + (i % 2) * 1200, t + 1.02 + i * .07, .05, .28, 'triangle', { ate: 2400 })); tom(1900, t + 1.42, .22, .28, 'sine', { ate: 3400, ataque: .02 }); return 1.7; } 
};
function tocar(nome) {
  if (document.hidden || (navigator.userActivation && !navigator.userActivation.hasBeenActive)) return;
  try {
    a ||= new (window.AudioContext || window.webkitAudioContext)();
    if (a.state === 'suspended') a.resume();
    const g = a.createGain(); g.gain.value = VOLUME[nome]; g.connect(a.destination);
    SONS[nome](mesa(a, g), a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
// dois sons no mesmo instante viram um só
function efeito(nome) {
  if (!ligado || performance.now() - ultimo < 250) return;
  ultimo = performance.now(); tocar(nome);
}
export const som = { certo: () => efeito('certo'), erro: () => efeito('erro'), pagina: () => efeito('pagina'), fim: () => efeito('fim') };
let falou = 0;
export function vozDoBicho() {
  if (!voz || performance.now() - falou < 900) return;
  falou = performance.now(); tocar('bicho');
}
