// O jogo fala com a tabela e com o código dele, e não com os de outro jogo da Code Fauna?
// Compara js/jogo/conta.js e js/jogo/metricas.js com o supabase/esquema.sql, sem rede e sem navegador.
// Uso: node testes/esquema.mjs
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const ler = f => fs.readFileSync(path.join(RAIZ, f), 'utf8');
const sql = ler('supabase/esquema.sql'), conta = ler('js/jogo/conta.js'), metricas = ler('js/jogo/metricas.js'), estado = ler('js/jogo/estado.js');
const C = JSON.parse(ler('conteudo/jogo.json'));

let falhas = 0, oks = 0;
const igual = (a, b, msg) => { if (a !== undefined && a === b) oks++; else { falhas++; console.log(`  FALHOU: ${msg} (no jogo: ${a}; no esquema: ${b})`); } };
const um = (txt, re) => txt.match(re)?.[1];

const tabela = um(sql, /create table if not exists public\.(progresso_\w+)/);
const curso = sql.match(/values \('([^']+)', '([^']+)', '[^']*', '[^']*', '([^']+)', '([^']+)', '([^']+)', (\d+)\)/) || [];
const [, jogo, sigla, tabelaCert, chave, campo, minimo] = curso;

igual(tabelaCert, tabela, 'o certificado confere a tabela que o esquema cria');
igual(um(conta, /const TABELA = '(\w+)'/), tabela, 'conta.js grava na tabela deste jogo');
igual(um(conta, /const JOGO = '([^']+)'/), jogo, 'conta.js emite o certificado deste jogo');
igual(/C\.emitir\(sb, JOGO, /.test(conta), true, 'a emissão usa a constante JOGO');
igual(um(metricas, /fila\.push\(\{ jogo: '([^']+)'/), jogo, 'metricas.js registra este jogo');
igual(um(sql, /select '([^']+)' as j\b/), jogo, 'a tabela eventos aceita este jogo');
igual(um(estado, /startsWith\('CF-(\w+)-'\)/), sigla, 'estado.js reconhece a sigla do certificado');
igual(C.ordem.length + (C.projeto ? 1 : 0), Number(minimo), 'o mínimo do certificado é o total de missões mais o projeto');
igual(new RegExp(`\\b${chave}: \\{\\}`).test(estado) && new RegExp(`\\b${campo}: false`).test(estado), true, 'o progresso guarda a chave e o campo que o banco confere');
// nenhuma outra tabela de progresso aparece no código do jogo
for (const f of fs.readdirSync(path.join(RAIZ, 'js/jogo')).filter(f => f.endsWith('.js')))
  for (const [t] of ler(`js/jogo/${f}`).matchAll(/progresso_[a-z]+/g)) igual(t, tabela, `js/jogo/${f} só cita a tabela deste jogo`);

console.log(`esquema: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
