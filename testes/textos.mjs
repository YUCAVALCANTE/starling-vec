// Confere se toda chave de texto usada no código, t('…'), existe no dicionário nos dois idiomas. Uso: node testes/textos.mjs
import fs from 'fs';
import { t, setLang } from '../js/jogo/i18n.js';
globalThis.document = { documentElement: {} };
const usadas = new Map(), dir = new URL('../js/jogo/', import.meta.url);
for (const f of fs.readdirSync(dir)) for (const m of fs.readFileSync(new URL(f, dir), 'utf8').matchAll(/\bt\('(\w+)'|quem\w+(?=')/g)) usadas.set(m[1] || m[0], f);
let falhas = 0;
for (const l of ['pt', 'en']) { setLang(l); for (const [k, f] of usadas) if (t(k) === k) { falhas++; console.log(`✗ falta ${k} (${l}), usada em ${f}`); } }
console.log(falhas ? `${falhas} textos faltando` : `textos ok: ${usadas.size} chaves`);
process.exit(falhas ? 1 : 0);
