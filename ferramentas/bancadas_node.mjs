// Carrega os vetores no Node, para conferir as bancadas fora do navegador.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import * as V from '../js/jogo/vetores.js';
const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const T = JSON.parse(fs.readFileSync(path.join(R, 'conteudo/textos.json'), 'utf8')), b = fs.readFileSync(path.join(R, 'conteudo/vetores.bin'));
V.porTextos(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength), { ...T, consultas: T.consultas.length });
V.porAssuntos(T.textos.map(x => x.j), T.consultas.map(q => !!q.nova));
export { V, T };
