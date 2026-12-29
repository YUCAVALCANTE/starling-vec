// Confere as bancadas e os céus rodando as contas de verdade: a solução escrita cumpre as metas, e o que a tela pede cabe no caderno (9 rodadas).
// Uso: node ferramentas/conferir_bancadas.mjs [--ver]
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { V } from './bancadas_node.mjs';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), C = JSON.parse(fs.readFileSync(path.join(R, 'conteudo/jogo.json'), 'utf8'));
const falhas = [], n = { bancadas: 0, ceus: 0 }, ver = process.argv.includes('--ver');
const F = { l2: (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]), l1: (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]), cos: (a, b) => 1 - (a[0] * b[0] + a[1] * b[1]) / Math.hypot(...a) / Math.hypot(...b) };
const cumpre = (r, m) => m.op === '>=' ? r[m.m] >= m.x - 1e-9 : r[m.m] <= m.x + 1e-9;

function bancada(onde, ex) {
  n.bancadas++; const ids = ex.campos.map(c => c.id), visto = {}; let u;
  for (const v0 of ex.solucao) {
    const v = { ...Object.fromEntries(ex.campos.map(c => [c.id, c.ini])), ...v0 };
    for (const c of ex.campos) { if (!c.ops.some(o => o.v === v[c.id])) falhas.push(`${onde}: ${c.id}=${v[c.id]} não existe`); (visto[c.id] ||= new Set()).add(v[c.id]); }
    u = V.experimento(ex.lab, { ...ex.fixos, ...v }); if (ver) console.log(onde, JSON.stringify(v), Object.entries(u).filter(x => typeof x[1] === 'number').map(([k, x]) => `${k}=${x.toFixed(3)}`).join(' '));
    for (const k of ex.colunas) if (!Number.isFinite(u[k])) falhas.push(`${onde}: coluna ${k} sem número`);
  }
  if (Object.keys(ex.solucao[0]).some(k => !ids.includes(k))) falhas.push(`${onde}: campo desconhecido na solução`);
  for (const m of ex.metas) if (!cumpre(u, m)) falhas.push(`${onde}: a solução não cumpre ${m.m} ${m.op} ${m.x} (deu ${u[m.m]})`);
  for (const [k, vs] of Object.entries(ex.cobrir || {})) for (const x of vs) if (!visto[k]?.has(x)) falhas.push(`${onde}: a solução não passa por ${k}=${x}`);
  if (ex.solucao.length > 9) falhas.push(`${onde}: mais rodadas do que o caderno guarda`);
  if (ex.prever && !ex.prever.ops[ex.prever.certa]) falhas.push(`${onde}: previsão sem certa`);
}
function ceu(onde, ex) {
  n.ceus++; const f = F[ex.medida], ord = ex.pontos.map((p, i) => [f(p.p, ex.consulta), i]).sort((a, b) => a[0] - b[0]), certos = ord.slice(0, ex.k).map(x => x[1]), viz = i => ex.ligacoes.filter(l => l.includes(i)).map(l => (l[0] === i ? l[1] : l[0]));
  if (ord[ex.k][0] - ord[ex.k - 1][0] < (ex.medida === 'cos' ? .003 : .4)) falhas.push(`${onde}: empate entre a última vizinha e a seguinte`);
  const med = new Set(); let atual = ex.inicio;
  if (ex.modo === 'caminhos') { [atual, ...viz(atual)].forEach(i => med.add(i)); for (const i of ex.solucao) { if (!viz(atual).includes(i)) falhas.push(`${onde}: não há ligação até ${i}`); atual = i; viz(i).forEach(x => med.add(x)); } }
  else if (ex.modo === 'regioes') { ex.solucao.forEach(r => ex.regioes[r].ids.forEach(i => med.add(i))); if (ex.regioes.flatMap(r => r.ids).length !== ex.pontos.length) falhas.push(`${onde}: ave sem região`); }
  else ex.solucao.forEach(i => med.add(i));
  if (!certos.every(i => med.has(i))) falhas.push(`${onde}: a solução perde uma vizinha`);
  if (ex.max && med.size > ex.max) falhas.push(`${onde}: a solução passa de ${ex.max} traços (${med.size})`);
  if (ex.modo === 'pivo') { const q = F.l2(ex.consulta, ex.pivo), pior = ord[ex.k - 1][0], p = ex.pontos.filter(x => Math.abs(F.l2(x.p, ex.pivo) - q) <= pior).length; if (p > ex.max) falhas.push(`${onde}: ${p} aves passam pelo piso, mas só cabem ${ex.max}`); }
}
const passar = (onde, ex) => { if (ex.tipo === 'bancada') bancada(onde, ex); if (ex.tipo === 'ceu') ceu(onde, ex); };
for (const m of Object.values(C.missoes)) [...m.etapas, m.transf, ...m.revisao].forEach((e, i) => passar(`${m.id}.${i + 1}`, e));
(C.projeto?.decisoes || []).forEach((d, i) => d.lab && passar(`projeto.${i + 1}`, d.lab));
console.log(`${n.bancadas} bancadas, ${n.ceus} céus`);
if (falhas.length) { console.log('FALHOU:\n  ' + falhas.join('\n  ')); process.exit(1); }
console.log('ok: toda bancada e todo céu têm solução, com as contas de verdade');
