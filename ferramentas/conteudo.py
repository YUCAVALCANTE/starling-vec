"""Starling.vec: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json.

O código das missões é escrito uma vez, com nomes em português, dentro de cod(...). A versão em inglês sai do
glossário abaixo, palavra por palavra (distancia_exata vira distance_exact). Comentários e frases vão entre «português|inglês».
ferramentas/conferir_codigo.py roda os dois idiomas."""
import keyword, re, builtins

GLOSS = dict(x.split("=") for x in """
consulta=query consultas=queries vetor=vector vetores=vectors texto=text textos=texts base=base distancia=distance distancias=distances diferenca=difference soma=total_sum raiz=root ordem=order
vizinhos=neighbours vizinho=neighbour perto=near mais=most proximos=nearest proximo=nearest medir=measure medidas=measured medida=measure ave=bird aves=birds bando=flock ponto=point pontos=points
normalizar=normalise tamanho=size tamanhos=sizes cosseno=cosine produto=product interno=inner cortar=chunk pedaco=piece pedacos=pieces inicio=start fim=end passo=step sobra=overlap palavras=words
dimensao=dimension dimensoes=dimensions estimar=estimate contagem=count raio=radius casca=shell volume=volume projetar=project direcoes=directions direcao=direction media=average centro=centre centros=centres
antes=before depois=after preservados=kept iguais=same buscar=search referencia=reference guardadas=stored guardada=stored piso=floor_of pior=worst achados=found achou=found achado=found feitas=done descartar=discard descartadas=discarded
regiao=region regioes=regions dono=owner donos=owners visitas=visits candidatos=candidates candidato=candidate ligacoes=links atual=current melhor=best voltas=rounds andar=walk entrada=entry vistos=seen visto=seen fila=queue
comprimir=compress abrir=unpack codigos=codes codigo=code menor=lowest maior=highest escala=scale reordenar=rerank completos=full curto=short curtos=short erro=error bytes=bytes memoria=memory numeros=numbers quantos=how_many
acerto=recall certos=truth certo=true_one precisao=precision valem=relevant vale=allowed filtrar=filter_by assunto=subject assuntos=subjects ids=ids atualizar=upsert remover=remove versao=version versoes=versions linha=row linhas=rows modelo=model
fundir=fuse listas=lists lista=items posicao=rank pontos_de=scores nota=score notas=scores palavra=word chave=key item=item glossario=glossary trecho=chunk trechos=chunks criado=created licenca=licence
resultado=result resultados=results valor=value valores=values total=total de=of da=of do=of em=in no=in na=in por=per com=with sem=without e=and ou=or a=a primeiro=first ultimo=last todos=all_of todas=all_of cada=each outro=other novo=new novos=new nova=new novas=new
um=one dois=two tres=three zero=zero vazio=empty vazia=empty igual=equal diferente=different longe=far reta=line quadrado=square letras=letters repetido=repeated ordem_certa=right_order limite=limit pequeno=small grande=large
exata=exact exato=exact rapida=fast rapido=fast mede=measures poda=prunes borda=border sozinho=alone mesma=same mesmo=same mudou=changed existe=exists some=vanishes fica=stays volta=returns beco=dead_end salto=hop saltos=hops
guarda=keeps perda=loss perto_de=near_to eixo=axis_of colunas=columns coluna=column matriz=matrix sorteio=rng metade=half dobro=double tabela=table indice=index norma=norm unidade=unit juntas=together sobrou=left faixa=range_of cheio=full parte=part partes=parts troca=swap
nao=not direto=direct triangulo=triangle alem=beyond conta=count grupo=group grupos=groups corta=cuts etapas=stages guardados=stored publicar=publish ate=to_ref duas=two uma=one sai=leaves acaso=chance dez=ten folha=sheet forma=shape girada=rotated muitas=many ruido=noise sombra=shadow tudo=everything usadas=used busca=search regua=ruler mao=hand sempre=always dentro=inside fora=outside quanto=how_much ranking=ranking peso=weight pesos=weights
""".split())
# palavras que já valem nos dois idiomas
IGUAIS = set(keyword.kwlist) | set(dir(builtins)) | set("""EXISTS IF binary_quantize start binary quantize inf isin cand dtype qr uniform abc abcd abcde abcdef svd compute_uv False True keepdims full_matrices self test tests py json csv md env ns os re append sort key reverse lower upper strip split join items keys values get copy pop insert remove extend update add index count find
np numpy array dot sqrt argsort argmin argmax argpartition linalg norm axis mean sum abs max min round astype uint8 int8 float32 float64 zeros ones where arange isclose allclose shape clip log log2 log10 exp T linspace random default_rng normal stack vstack tolist size ndim concatenate unique cumsum
q x y z i j k n m d r s v p b c w u t g f ef M X W C A B Q R P Qx LmT math heapq heappush heappop set sql txt import main total base code item normal zero id embedding vector l2 cos l1 rrf id_ None pytest approx o a e nbytes keepdims
SELECT FROM WHERE ORDER BY LIMIT CREATE TABLE INDEX ON USING WITH INSERT INTO VALUES UPDATE SET DELETE AND OR AS ASC DESC NOT NULL PRIMARY KEY EXTENSION CONFLICT DO EXCLUDED BEGIN COMMIT LOCAL hnsw iterative_scan strict_order iterative scan strict order ivfflat vector_cosine_ops vector_l2_ops vector_ip_ops halfvec bit bigint text timestamptz lists probes m ef_construction ef_search now""".split())
_ID = re.compile(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_0-9]*")
FALTAM = set()

def _palavra(w):

    if w in GLOSS: return GLOSS[w]
    if w.lower() in GLOSS: g = GLOSS[w.lower()]; return g.upper() if w.isupper() and len(w) > 1 else g[0].upper() + g[1:] if w[0].isupper() else g
    return None

def _nome(m, avisa=True):
    w = m.group(0)
    if w in IGUAIS: return w
    t = _palavra(w)
    if t: return t
    sai = []
    for p in re.split(r"(_|\d+)", w):
        if not p or p == "_" or p.isdigit(): sai.append(p); continue
        t = _palavra(p) if p not in ("test",) else p
        if t is None:
            if avisa and p not in IGUAIS and p.lower() not in IGUAIS: FALTAM.add(p)
            t = p
        sai.append(t)
    return "".join(sai)

def traduz(src, avisa=True):
    """Só o código; o que está em «pt|en» já vem escrito nos dois idiomas."""
    partes = re.split(r"(«[^»]*»)", src)
    return "".join(p[1:-1].split("|")[1] if p.startswith("«") else _ID.sub(lambda m: _nome(m, avisa), p) for p in partes)

def cod(src):
    if isinstance(src, dict): return src
    src = src.strip("\n")
    return {"pt": re.sub(r"«([^|»]*)\|[^»]*»", r"\1", src), "en": traduz(src)}

def L(pt, en):
    """Texto nos dois idiomas. Dentro de `crases`, o código pode ficar em português nos dois: o inglês é traduzido pelo glossário."""
    return {"pt": pt, "en": re.sub(r"`([^`]+)`", lambda m: "`" + traduz(m.group(1), False) + "`", en)}

# ---------- contextos ----------
def codigo(arquivo, src): return {"tipo": "codigo", "arquivo": cod(arquivo), "codigo": cod(src)}
def saida(pt, en=None, titulo=None): return {"tipo": "saida", "texto": L(pt, en) if en else cod(pt), **({"titulo": titulo} if titulo else {})}
def tabela(colunas, linhas, legenda=None): return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None): return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)


def cacar(enunciado, arquivo, src, alvos, explica, pistas, porques=None, contexto=None):
    """Marcar linhas do código. alvos = trechos (em português) que identificam cada linha certa; porques = {trecho: por que não é essa}."""
    c = cod(src); pt, en = c["pt"].split("\n"), c["en"].split("\n"); assert len(pt) == len(en)
    def onde(t):
        q = [i for i, l in enumerate(pt) if t in l]; assert len(q) == 1, (t, q); return q[0]
    return _base("cacar", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), linhas=[a if a == b else {"pt": a, "en": b} for a, b in zip(pt, en)], alvos=sorted(onde(a) for a in alvos),
                 porques={str(onde(k)): v for k, v in (porques or {}).items()} or None)

def ceu(enunciado, pontos, consulta, k, solucao, explica, pistas, medida="l2", modo=None, max=None, contexto=None, **extra):
    """pontos = [(x, y, rótulo)]. solucao = o que tocar, em ordem: aves (livre, pivo, caminhos) ou regiões (regioes)."""
    P = [{"p": [x, y], "t": t} for x, y, t in pontos]
    return _base("ceu", enunciado, explica, pistas, contexto, pontos=P, consulta=list(consulta), k=k, medida=medida, modo=modo, max=max, solucao=solucao, **extra)

def op(v, pt, en=None): return {"v": v, "t": L(pt, en or pt)}
def param(id, rot, ops, ini=None, nota=None, curto=None):
    d = {"id": id, "rot": rot, "ops": ops}
    if ini is not None: d["ini"] = ini
    if nota: d["nota"] = nota
    if curto: d["curto"] = curto
    return d
def meta(texto, m, op, x, porque=None): return {"t": texto, "m": m, "op": op, "x": x, **({"porque": porque} if porque else {})}
def prever(q, ops, certa, fim): return {"q": q, "ops": ops, "certa": certa, "fim": fim}
def bancada(enunciado, lab, campos, colunas, solucao, explica, pistas, metas=None, cobrir=None, cobrirTx=None, prever=None, graf=None, fixos=None, contexto=None):
    """solucao = lista de configurações para rodar, na ordem; a última precisa cumprir todas as metas."""
    assert metas or cobrir; assert not cobrir or cobrirTx
    return _base("bancada", enunciado, explica, pistas, contexto, lab=lab, campos=campos, colunas=colunas, solucao=solucao, metas=metas or [], cobrir=cobrir, cobrirTx=cobrirTx, prever=prever, graf=graf, fixos=fixos or {})

# ---------- busca nos textos de verdade (números medidos agora, a partir dos vetores guardados) ----------
import json
from pathlib import Path
_R = Path(__file__).resolve().parent.parent / "conteudo"
_T = json.loads((_R / "textos.json").read_text(encoding="utf-8"))
def _vet(arq, esc):
    import numpy as np
    return np.frombuffer((_R / arq).read_bytes(), "<i2").reshape(-1, 384) / 32767 * esc
JOGO = {"gecko-test": L("testes", "testing"), "heron-arch": L("arquitetura", "architecture"), "koala-app": L("aplicativos", "apps"), "orca-ml": L("MLOps", "MLOps"), "axolotl-dl": L("redes neurais", "neural networks"),
        "collie-dev": L("agentes de código", "coding agents"), "eel-grid": L("energia elétrica", "electric power"), "bear-price": L("preços na padaria", "bakery pricing")}
def achados(pergunta, k=4, cons="en", base="en", legenda=None, ate=None):
    """Tabela com os k textos mais próximos de uma consulta de verdade, pelo cosseno. cons/base: idioma do texto que virou vetor."""
    import numpy as np
    V = {"en": _vet("vetores.bin", _T["escala"]), "pt": _vet("vetores-pt.bin", _T["escalaPt"])}; j = next(i for i, q in enumerate(_T["consultas"]) if q["pt"] == pergunta)
    n = ate or _T["n"]; s = V[base][:n] @ V[cons][_T["n"] + j]; o = np.argsort(-s)[:k]; f = lambda x: L(f"{1 - x:.2f}".replace(".", ","), f"{1 - x:.2f}")
    return tabela([L("Lugar", "Rank"), L("Texto", "Text"), L("Assunto", "Subject"), L("Distância de cosseno", "Cosine distance")],
        [[str(a + 1), L(f"{_T['textos'][i]['t']['pt']}: {_T['textos'][i]['d']['pt']}", f"{_T['textos'][i]['t']['en']}: {_T['textos'][i]['d']['en']}"), JOGO[_T["textos"][i]["j"]], f(s[i])] for a, i in enumerate(o)], legenda or L(f"Consulta: “{_T['consultas'][j]['pt']}”", f"Query: “{_T['consultas'][j]['en']}”"))

def caso(nome, depois="", antes="", espera="passa", porque=None):
    return {"nome": nome, "antes": cod(antes), "depois": cod(depois), "espera": espera, **({"porque": porque} if porque else {})}

def python(enunciado, arquivo, inicial, casos, solucao, explica, pistas, fixo=None, contexto=None):
    """A pessoa escreve Python de verdade. fixo = (arquivo, código) só para ler; se o caso precisar dele, vai em `antes`."""
    return _base("codigo", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), inicial=cod(inicial), casos=casos, solucao=cod(solucao),
                 fixo={"arquivo": cod(fixo[0]), "codigo": cod(fixo[1])} if fixo else None)

def termo(t, d): return {"t": t, "d": d}

def missao(id, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, desafio=False):
    assert quem in ("starling", "garca", "tico")
    assert len(etapas) == 2 and all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": int(id[1:3]), "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if desafio: d["desafio"] = True
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Traço", "Stroke"), "frase": L("Transformar texto em número e medir o que está perto.", "Turn text into numbers and measure what's near.")},
    {"nome": L("Névoa", "Fog"), "frase": L("O que muda quando cada texto tem centenas de números.", "What changes when each text has hundreds of numbers.")},
    {"nome": L("Voo", "Flight"), "frase": L("Achar sem olhar tudo: os índices, por dentro.", "Finding without looking at everything: indexes, from the inside.")},
    {"nome": L("Papel", "Paper"), "frase": L("Cuidar do banco no dia a dia e provar que a busca serve.", "Running the database day to day and proving the search works.")},
]
MUNDOS = [
    (1, "First Stroke", L("O que é um banco vetorial e o que ele responde", "What a vector database is and what it answers")),
    (2, "Rulers", L("Distância euclidiana, Manhattan, cosseno e produto interno", "Euclidean, Manhattan, cosine and inner product")),
    (3, "Meaning", L("De onde vêm os vetores: modelo, idioma e trecho", "Where vectors come from: model, language and chunk")),
    (4, "Fog", L("Por que 384 dimensões enganam a intuição", "Why 384 dimensions fool your intuition")),
    (5, "Folded Paper", L("Quantas direções os dados usam de verdade", "How many directions the data really uses")),
    (6, "Shadow", L("Encurtar vetores e desconfiar de mapa bonito", "Shortening vectors and distrusting pretty maps")),
    (7, "Triangle", L("Descartar sem medir, com garantia", "Discarding without measuring, guaranteed")),
    (8, "Regions", L("Índice por grupos (IVF) e a vizinha da borda", "Cluster index (IVF) and the neighbour across the line")),
    (9, "Paths", L("Índice em grafo (HNSW), saltos e becos", "Graph index (HNSW), hops and dead ends")),
    (10, "Light Ink", L("Vetores menores: quantização e reordenação", "Smaller vectors: quantisation and reranking")),
    (11, "Seasons", L("Filtro, entrada e saída de dados, avaliação", "Filters, inserts, deletes and evaluation")),
    (12, "Murmuration", L("Busca híbrida, escolha do banco e entrega", "Hybrid search, choosing a database and delivering")),
]
