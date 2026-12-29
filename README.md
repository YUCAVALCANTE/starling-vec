# Starling.vec

**Meça menos. Perca pouco. Saiba por quê.** · *Measure less. Miss little. Know why.*

Jogo gratuito e bilíngue (PT/EN) para aprender **bancos de dados vetoriais** por dentro: como um texto vira uma lista de números, o que quer dizer "perto", por que 384 dimensões enganam a intuição, como os índices (IVF, HNSW, quantização) ganham tempo e o que cada um perde. É o 44º jogo da [Code Fauna](https://yucavalcante.com/code-fauna/).

- Jogar: https://yucavalcante.com/starling-vec/
- Ementa: https://yucavalcante.com/starling-vec/ementa/
- Aulas para ler, sem JavaScript: https://yucavalcante.com/starling-vec/aulas/

## O que tem

- 12 mundos, 36 missões, um caso novo em cada uma e um projeto final com nota. Cerca de 16 horas.
- **Céu**: poucas aves no papel, uma consulta e um limite de traços. Medir custa tinta.
- **Bancada**: preveja, escolha a configuração, rode e leia o caderno. As contas são feitas na hora, no navegador.
- **Python com NumPy** rodando no navegador (Pyodide), e consultas SQL do pgvector para ler e corrigir.
- **Oficina livre**: procurar por sentido no acervo, medir os métodos sem objetivo e desenhar a sua própria tabela.
- Certificado, revisão espaçada, "Já sei um pouco" e conta opcional.

O acervo são 624 definições dos glossários dos jogos da Code Fauna, com vetores do modelo aberto [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) (384 dimensões, Apache 2.0). O modelo não roda no navegador: os vetores já vêm prontos em `conteudo/`.

## Como mexer

Site estático, sem etapa de build. Para abrir: `python3 -m http.server 8765` na raiz.

| Onde | O quê |
| --- | --- |
| `ferramentas/ato1.py` a `ato4.py`, `projeto_final.py` | missões e projeto, nos dois idiomas |
| `ferramentas/gerar_conteudo.py`, `gerar_paginas.py` | escrevem `conteudo/jogo.json`, a página do jogo, a ementa e as aulas |
| `ferramentas/gerar_vetores.py` | refaz o acervo e os vetores |
| `ferramentas/arte/` | desenha cenas, personagens e peças em tinta |
| `js/jogo/vetores.js` | distâncias, IVF, HNSW, quantização, PCA e estimativa de dimensão |
| `js/jogo/ceu.js`, `bancada.js`, `oficina.js` | os exercícios de medir e a oficina livre |

## Testes

```sh
python3 ferramentas/gerar_conteudo.py --conferir && python3 ferramentas/gerar_paginas.py --conferir
python3 ferramentas/conferir_respostas.py && python3 ferramentas/conferir_codigo.py && node ferramentas/conferir_bancadas.mjs
mkdir -p code-fauna/js && echo "// vazio" > code-fauna/js/medicao.js
npm install --no-save playwright axe-core && python3 -m http.server 8765 &
node testes/jogo.mjs && node testes/conta.mjs && node testes/acessibilidade.mjs
```

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Fontes tipográficas sob SIL OFL (`fontes/`). Nome e logo seguem a política de marca da Code Fauna.
