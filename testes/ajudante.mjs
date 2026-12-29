// Ajudante dos testes do Starling.vec: responde cada tipo de exercício pela interface, usando a resposta certa do conteúdo.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
export const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
export const C = JSON.parse(fs.readFileSync(path.join(RAIZ, 'conteudo/jogo.json'), 'utf8'));
const tx = (o, l = 'pt') => typeof o === 'string' ? o : o[l];
const limpa = s => s.replace(/\*\*/g, '').replace(/\s+/g, ' ').trim();

export async function responder(p, ex, certo = true) {
  const corpo = p.locator('.foco-corpo');
  if (ex.tipo === 'escolha') {
    const i = ex.opcoes.findIndex(o => o.certa === certo);
    await corpo.locator('.fichas label').nth(i).click();
  } else if (ex.tipo === 'multipla') {
    for (const [i, o] of ex.opcoes.entries()) if (o.certa) await corpo.locator('.fichas label').nth(i).click();
  } else if (ex.tipo === 'classificar') {
    for (const [i, it] of ex.itens.entries()) {
      let k = ex.categorias.findIndex(c => c.id === it.cat);
      if (!certo && i === 0) k = (k + 1) % ex.categorias.length; // erra de propósito o primeiro item
      await corpo.locator('fieldset.item-cl').nth(i).locator('.gaveta-op').nth(k).click();
    }
  } else if (ex.tipo === 'ordenar') {
    const certos = ex.itens.map(o => limpa(tx(o)));
    for (let pos = 0; pos < certos.length; pos++) {
      for (let g = 0; g < 20; g++) {
        const atuais = (await corpo.locator('.ord-item .ft').allTextContents()).map(limpa);
        const onde = atuais.indexOf(certos[pos]);
        if (onde === pos) break;
        await corpo.locator('.ord-item').nth(onde).locator('.ord-btn').first().click();
      }
    }
  } else if (ex.tipo === 'cacar') {
    const marcas = corpo.locator('.df-cacar input'), txt = ex.linhas.map(l => typeof l === 'string' ? l : l.pt), dif = txt.some(l => /^[+-]/.test(l) && !l.startsWith('--')), muda = txt.map((l, i) => [l, i]).filter(([l]) => dif ? /^[+-]/.test(l) : l.trim()).map(([, i]) => i);
    for (const i of certo ? ex.alvos : [muda.find(i => !ex.alvos.includes(i))]) await marcas.nth(muda.indexOf(i)).check();
  } else if (ex.tipo === 'ceu') {
    // toca nas aves (ou abre as regiões, ou voa pelas ligações) na ordem da solução; errado = mede só a mais distante
    const alvo = ex.modo === 'regioes' ? corpo.locator('.ceu-regs button') : corpo.locator('.ave-bt');
    for (const i of certo ? ex.solucao : [ex.modo ? ex.solucao[0] : ex.pontos.length - 1]) await alvo.nth(i).click();
  } else if (ex.tipo === 'bancada') {
    // prevê, escolhe e roda cada configuração da solução, como uma pessoa
    if (ex.prever) { const pv = corpo.locator('.prever input').first(); if (await pv.isEnabled()) await corpo.locator('.prever input').nth(ex.prever.certa).check(); }
    for (const v of certo ? ex.solucao : ex.solucao.slice(0, 1)) {
      for (const [k, c] of ex.campos.entries()) if (v[c.id] !== undefined) await corpo.locator('.ms-campo:not(.prever)').nth(k).locator('input').nth(c.ops.findIndex(o => o.v === v[c.id])).check();
      await corpo.locator('.ms-soltar').click();
      await p.waitForFunction(() => { const b = document.querySelector('.foco-corpo .ms-soltar'); return b && !b.disabled && document.querySelector('.foco-corpo .bc-tab'); }, null, { timeout: 60000 });
    }
  } else if (ex.tipo === 'codigo') {
    await corpo.locator('.ed-area').fill(tx(certo ? ex.solucao : ex.inicial, await p.evaluate(() => document.documentElement.lang === 'en' ? 'en' : 'pt')));
  } else if (ex.tipo === 'numero') {
    await corpo.locator('input.num-campo').fill(String(ex.resposta).replace('.', ','));
  } else throw new Error('tipo ' + ex.tipo);
}

// Pyodide: no CI vem do CDN; sem acesso ao CDN, PYODIDE=/pasta/do/pacote serve os mesmos arquivos do npm. cair: simula a internet fora.
export async function cdn(ctx, { cair = false } = {}) {
  const pasta = process.env.PYODIDE;
  if (!cair && !pasta) return;
  await ctx.route('https://cdn.jsdelivr.net/**', r => {
    const f = !cair && path.join(pasta, new URL(r.request().url()).pathname.split('/').pop());
    if (!f || !fs.existsSync(f)) return r.abort();
    const tipo = { js: 'text/javascript', wasm: 'application/wasm', json: 'application/json' }[f.split('.').pop()] || 'application/octet-stream';
    return r.fulfill({ path: f, contentType: tipo, headers: { 'access-control-allow-origin': '*' } });
  });
}

export const CHAVE = 'starling-vec:v1';
export const botao = (p, nome) => p.locator('.piso-botoes .btn', { hasText: nome });

// Joga uma missão inteira; devolve a página na tela de fim
export async function jogarMissao(p, base, id, { aoExercicio } = {}) {
  const mi = C.missoes[id];
  // começa do início da missão (sem retomar de onde parou) e recarrega a página
  await p.evaluate(([m, k]) => { try { const e = JSON.parse(localStorage.getItem(k)); if (e?.missoes?.[m]) { e.missoes[m].passo = 0; localStorage.setItem(k, JSON.stringify(e)); } } catch { /* nada */ } }, [id, CHAVE]).catch(() => {});
  await p.goto(`${base}?m=${id}#/missao/${id}`);
  await botao(p, 'Começar a missão').click();
  for (const [k, ex] of [...mi.etapas, mi.transf].entries()) {
    await p.locator('.foco-corpo h1').waitFor();
    if (aoExercicio) await aoExercicio(ex, k);
    await responder(p, ex);
    await botao(p, 'Verificar').click();
    await p.locator('.retorno.ok').waitFor({ timeout: 60000 }).catch(async () => {
      throw new Error(`${id} exercício ${k + 1} (${ex.tipo}) não ficou certo: ${await p.locator('.retorno').textContent().catch(() => '')}`);
    });
    await botao(p, 'Seguir').click();
  }
  await botao(p, 'Anotar e concluir').click();
  await p.locator('.fim').waitFor();
}

export async function fazerProjeto(p, base) {
  await p.goto(`${base}#/projeto`);
  await botao(p, 'Começar').click();
  for (const d of C.projeto.decisoes) {
    await p.locator('.foco-corpo h1').waitFor();
    const tema = await p.locator('.foco-corpo .kicker').first().textContent();
    if (d.lab) {
      await responder(p, { ...d.lab, enunciado: d.enunciado });
      await botao(p, 'Registrar').click();
      await p.waitForFunction(t => document.querySelector('.foco-corpo .kicker')?.textContent !== t, tema, { timeout: 60000 });
      continue;
    }
    const melhor = d.opcoes.reduce((m, o, i) => o.pontos > d.opcoes[m].pontos ? i : m, 0);
    await p.locator('.foco-corpo .fichas label').nth(melhor).click();
    await botao(p, 'Registrar').click();
  }
  await p.locator('.parecer').waitFor();
}
