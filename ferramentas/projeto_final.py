"""Projeto final do Starling.vec: "O bando de textos". Dez passos, 100 pontos, sem dica."""
from conteudo import *

def dec(tema, dim, lab, pontos, ok, nao, essencial=False, contexto=None):
    e = {k: v for k, v in lab.items() if k != "enunciado"}
    d = {"tema": tema, "dimensao": dim, "enunciado": lab["enunciado"], "lab": e, "pontos": pontos, "porque_ok": ok, "porque_nao": nao}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
def esc(tema, dim, enunciado, opcoes, essencial=False, contexto=None):
    d = {"tema": tema, "dimensao": dim, "enunciado": enunciado, "opcoes": [{"texto": t, "pontos": p, "porque": q} for t, p, q in opcoes]}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
V = L("—", "—"); PV = [V, V]

PEDIDO = nota(L("Mestra Garça: “Quero que qualquer aluno ache a definição certa escrevendo com as próprias palavras. São 494 definições em inglês de seis cursos, com licença aberta, e as perguntas também virão em inglês. O servidor é pequeno: os vetores podem ocupar **no máximo um quarto** da memória de hoje.”", "Master Heron: “I want any student to find the right definition by writing in their own words. There are 494 definitions in English from six courses, openly licensed, and questions will come in English too. The server is small: the vectors may take **at most a quarter** of today's memory.”"), L("O pedido", "The request"))

PROJETO = {
 "id": "projeto-final", "minimo": 75,
 "titulo": L("O bando de textos", "The flock of texts"),
 "cenario": L("Hoje quem pinta é você. O glossário da Code Fauna precisa de uma **busca por sentido**, num servidor pequeno. Do primeiro vetor até a nota de entrega, com textos de verdade. E, no meio do caminho, o acervo vai mudar.", "Today you're the painter. Code Fauna's glossary needs a **search by meaning**, on a small server. From the first vector to the delivery note, with real texts. And halfway through, the collection is going to change."),
 "como": L("São dez passos, sem dica. Vale 100 pontos e passa com **75**.\n- Quatro passos são **essenciais**: a busca em duas etapas, o acerto por assunto, a revisão do SQL e a decisão sobre os textos novos. Neles, só o acerto completo vale.\n- Dá para refazer quantas vezes quiser. Vale a melhor nota.\n- No fim, você leva o parecer por dimensão e uma nota de entrega.", "There are ten steps and no hints. It's worth 100 points and the pass mark is **75**.\n- Four steps are **essential**: the two-stage search, recall by subject, the SQL review and the decision on the new texts. On those, only a fully right answer counts.\n- You can redo it as many times as you like. Your best score counts.\n- At the end you get a verdict for each dimension and a delivery note."),
 "entrega": L("""TÍTULO
Busca por sentido no glossário

O QUE É
A pessoa escreve com as próprias palavras e recebe as cinco definições mais próximas.

DE ONDE VEM
624 definições dos glossários da Code Fauna (494 do começo e 130 que chegaram depois), em inglês.
Modelo all-MiniLM-L6-v2, 384 números, vetores normalizados, distância de cosseno.

COMO FUNCIONA
Vetores em int8 (um quarto da memória) para achar 50 candidatos, vetor completo para a ordem final.

O QUE FOI MEDIDO
Acerto contra a busca exata, separado por assunto, com 30 perguntas.
Relevância julgada por pessoas: ainda por fazer.

LIMITES
Perguntas em português dão resultados ruins: o modelo foi treinado com inglês.
A busca sempre devolve cinco textos, mesmo quando nenhum serve.
30 perguntas são poucas para prometer um número.
O int8 roda no programa, em NumPy. Se a busca for para o pgvector, o caminho é halfvec, ou bit com reordenação.

COMO ATUALIZAR E VOLTAR ATRÁS
Texto novo ou mudado gera vetor novo; texto apagado leva o vetor junto.
A versão anterior do índice fica guardada até a nova ser conferida.""", """TITLE
Search by meaning in the glossary

WHAT IT IS
People write in their own words and get the five nearest definitions.

WHERE IT COMES FROM
624 definitions from Code Fauna's glossaries (494 at first and 130 that arrived later), in English.
Model all-MiniLM-L6-v2, 384 numbers, normalised vectors, cosine distance.

HOW IT WORKS
Vectors in int8 (a quarter of the memory) to find 50 candidates, full vector for the final order.

WHAT WAS MEASURED
Recall against exact search, split by subject, with 30 questions.
Relevance judged by people: still to be done.

LIMITS
Questions in Portuguese give poor results: the model was trained on English.
The search always returns five texts, even when none fits.
30 questions are too few to promise a figure.
The int8 step runs in the program, in NumPy. If the search moves to pgvector, the route is halfvec, or bit with reranking.

HOW TO UPDATE AND ROLL BACK
A new or changed text gets a new vector; a deleted text takes its vector along.
The previous version of the index is kept until the new one has been checked."""),
 "decisoes": [
  esc(L("O que é um bom resultado", "What a good result is"), "experimento", L("Antes de medir qualquer coisa, como você define “a busca funciona”?", "Before measuring anything, how do you define “the search works”?"),
    [(L("“As distâncias dos primeiros resultados ficam abaixo de 0,5”", "“The first results' distances are below 0.5”"), 0, L("Distância baixa não quer dizer texto útil, e o 0,5 veio de onde?", "A low distance doesn't mean a useful text, and where did 0.5 come from?")),
     (L("“Em perguntas reais, a definição certa está entre as 5 primeiras”", "“On real questions, the right definition is among the first 5”"), 5, L("Dá para conferir com pessoas, e fala do que o aluno precisa.", "You can check it with people, and it's about what the student needs.")),
     (L("“O índice devolve o mesmo que a busca exata em 99% das vezes”", "“The index returns the same as exact search 99% of the time”"), 2, L("É uma boa prova para o índice, e não diz se o resultado serve.", "A good test for the index, but it doesn't say whether the result is useful."))], contexto=[PEDIDO]),
  dec(L("A forma dos dados", "The data's shape"), "forma", bancada(L("Meça a estrutura do glossário com as duas amostras e, para comparar, o bando ao acaso", "Measure the glossary's structure with both sample sizes and, for comparison, the random flock"), "folha",
    [param("base", L("O bando", "The flock"), [op("textos", "Textos do glossário", "Glossary texts"), op("nevoa", "Ao acaso", "Random")]), param("n", L("Aves na amostra", "Birds in the sample"), [op(100, "100"), op(400, "400")])], ["dim", "de", "ate"],
    [{"base": "textos", "n": 100}, {"base": "textos", "n": 400}, {"base": "nevoa", "n": 400}], V, PV, cobrir={"base": ["textos", "nevoa"], "n": [100, 400]}, cobrirTx=L("Medir os dois bandos e usar as duas amostras", "Measure both flocks and use both sample sizes")), 10,
    L("Agora você tem uma faixa e uma comparação, e não um número solto.", "Now you have a range and a comparison, not a lone number."), L("Faltou medir um dos bandos ou uma das amostras.", "One of the flocks or sample sizes wasn't measured.")),
  esc(L("Ler a medida", "Reading the measurement"), "forma", L("Os textos deram entre 12 e 23, conforme a amostra. O acaso deu mais de 80. O que você escreve no relatório?", "The texts gave between 12 and 23, depending on the sample. Random gave over 80. What do you write in the report?"),
    [(L("“A dimensão real do glossário é 17,5, a média das medidas”", "“The glossary's true dimension is 17.5, the average of the measurements”"), 0, L("A média inventa um valor exato que o método não dá.", "The average invents an exact value the method doesn't give.")),
     (L("“O glossário cabe em 23 colunas, então vamos cortar o resto”", "“The glossary fits in 23 columns, so let's cut the rest”"), 0, L("As direções usadas estão espalhadas em todas as colunas e podem ser curvas.", "The used directions are spread over all the columns and may be curved.")),
     (L("“De 12 a 23, conforme a amostra: há estrutura, bem longe do acaso”", "“12 to 23 depending on the sample: there's structure, far from chance”"), 10, L("Faixa, condição e o que ela sugere. Sem prometer demais.", "A range, a condition and what it suggests. No overpromising."))]),
  esc(L("A régua", "The ruler"), "forma", L("Um colega vai trazer mais textos, com vetores do mesmo modelo, mas **sem normalizar**. A base usa produto interno. O que fazer?", "A colleague will bring more texts, with vectors from the same model but **not normalised**. The base uses inner product. What do you do?"),
    [(L("Normalizar os vetores dele antes de guardar, e conferir os comprimentos", "Normalise their vectors before storing, and check the lengths"), 10, L("Com todos medindo 1, o produto interno volta a comparar só a direção.", "With everything at length 1, inner product goes back to comparing direction only.")),
     (L("Guardar como estão, porque o modelo é o mesmo nas duas partes", "Store them as they are, since the model is the same for both"), 0, L("Os compridos subiriam na lista sem merecer.", "The long ones would climb the list undeservedly.")),
     (L("Trocar a régua para euclidiana, que não se importa com comprimento", "Switch the ruler to Euclidean, which doesn't care about length"), 0, L("Ela se importa, e muito: quem ignora o comprimento é o cosseno.", "It cares a great deal: cosine is the one that ignores length."))]),
  dec(L("Caber no servidor", "Fitting the server"), "metodos", bancada(L("O pedido limita os vetores a um quarto da memória. Chegue a 98% de acerto dentro disso", "The request limits vectors to a quarter of the memory. Reach 98% recall within that"), "tinta",
    [param("bits", L("Bits por número", "Bits per number"), [op(32, "32"), op(16, "16"), op(8, "8"), op(4, "4"), op(1, "1")]), param("cand", L("Candidatos conferidos com o vetor completo", "Candidates checked with the full vector"), [op(0, "nenhum", "none"), op(20, "20"), op(50, "50")], ini=0)], ["acerto", "memoria"],
    [{"bits": 8, "cand": 50}], V, PV, metas=[meta(L("Acerto de 98% ou mais", "Recall of 98% or more"), "acerto", ">=", .98), meta(L("No máximo 25% da memória", "At most 25% of the memory"), "memoria", "<=", .25)], graf="memoria"), 10,
    L("Dentro do limite e com acerto alto, medido já com o acervo completo, de 624 textos. Mais de uma configuração serve; a mais simples costuma dar menos trabalho depois.", "Within the limit and with high recall, already measured on the full collection of 624 texts. More than one setting works; the simplest usually means less work later."), L("Uma das duas metas não foi cumprida na última rodada.", "One of the two goals wasn't met in the last run.")),
  dec(L("A busca em duas etapas", "The two-stage search"), "metodos", python(L("Escreva a busca: `cand` candidatos com os códigos comprimidos, e os `k` melhores pela distância dos vetores completos", "Write the search: `cand` candidates using the compressed codes, then the best `k` by distance on the full vectors"), "duas_etapas.py", """
import numpy as np

def buscar(consulta, codigos, escala, completos, cand, k):
    «# codigos: int8   completos: float32   valor ≈ código × escala|# codes: int8   full: float32   value ≈ code × scale»
    return []
""", [caso(L("A ordem final usa os vetores completos", "The final order uses the full vectors"), "import numpy as np\ndef test_ordem():\n    completos = np.array([[0.44], [0.40], [0.90]])\n    codigos = np.array([[0], [0], [1]], dtype=np.int8)\n    assert [int(i) for i in buscar(np.array([0.41]), codigos, 1.0, completos, 2, 2)] == [1, 0]"),
      caso(L("Quem não é candidato fica de fora", "Non-candidates stay out"), "import numpy as np\ndef test_fora():\n    completos = np.array([[0.41], [0.45], [0.43]])\n    codigos = np.array([[9], [0], [1]], dtype=np.int8)\n    assert [int(i) for i in buscar(np.array([0.41]), codigos, 0.5, completos, 2, 1)] == [2]"),
      caso(L("Com folga, iguala a busca exata", "With slack, it matches exact search"), "import numpy as np\ndef test_exata():\n    completos = np.random.default_rng(9).normal(size=(400, 32))\n    escala = np.abs(completos).max() / 127\n    codigos = np.round(completos / escala).astype(np.int8)\n    q = completos[5] + 0.1\n    exata = np.argsort(np.linalg.norm(completos - q, axis=1))[:5].tolist()\n    assert [int(i) for i in buscar(q, codigos, escala, completos, 40, 5)] == exata")],
     """
import numpy as np

def buscar(consulta, codigos, escala, completos, cand, k):
    curto = np.linalg.norm(codigos * escala - consulta, axis=1)
    candidatos = np.argsort(curto)[:cand]
    exata = np.linalg.norm(completos[candidatos] - consulta, axis=1)
    return candidatos[np.argsort(exata)[:k]]
""", V, PV), 15, L("Rascunho para achar, vetor completo para decidir, e as posições voltam na numeração da base.", "Draft to find, full vector to decide, and positions come back in the base's numbering."), L("Um dos testes não passou. Confira a escala, o corte em `cand` e se você devolve posições da base.", "One of the tests failed. Check the scale, the cut at `cand` and whether you return positions in the base."), True),
  esc(L("Índice ou não", "Index or no index"), "metodos", L("São 494 textos. A busca em todos leva menos de um milissegundo. Você cria um índice HNSW?", "There are 494 texts. Searching all of them takes under a millisecond. Do you create an HNSW index?"),
    [(L("Sim, porque toda busca vetorial profissional usa índice", "Yes, because every professional vector search uses an index"), 0, L("Profissional é medir antes. Aqui não há lentidão para curar.", "Professional means measuring first. There's no slowness here to cure.")),
     (L("Sim, com M alto, para o acerto chegar perto da busca exata", "Yes, with a high M, so recall gets close to exact search"), 0, L("A exata já está aí, de graça, com 100%.", "Exact search is already there, for free, at 100%.")),
     (L("Não agora: a exata resolve, e anoto a partir de quando rever", "Not now: exact does it, and I note when to revisit"), 5, L("Menos peças para cuidar, e um aviso para o dia em que a base crescer.", "Fewer parts to look after, and a reminder for the day the base grows."))]),
  dec(L("Acerto por assunto", "Recall by subject"), "experimento", python(L("Chegaram 130 textos de assuntos novos. Calcule o acerto **separado por assunto** da pergunta", "130 texts on new subjects have arrived. Work out recall **split by the question's subject**"), "acerto.py", """
def acerto(achados, certos, assuntos):
    «# achados[j] e certos[j]: listas de ids da pergunta j   assuntos[j]: o assunto dela|# found[j] and truth[j]: id lists for question j   subjects[j]: its subject»
    «# devolva um dicionário {assunto: acerto de 0 a 1}|# return a dictionary {subject: recall from 0 to 1}»
    return {}
""", [caso(L("Cada assunto com o seu número", "Each subject gets its own figure"), "def test_dois():\n    assert acerto([[1, 2], [3, 9]], [[1, 2], [3, 4]], ['a', 'b']) == {'a': 1.0, 'b': 0.5}"),
      caso(L("Várias perguntas do mesmo assunto se juntam", "Several questions on one subject are pooled"), "def test_media():\n    assert acerto([[1, 2], [7, 8]], [[2, 1], [5, 6]], ['a', 'a']) == {'a': 0.5}"),
      caso(L("A ordem dos ids não importa", "The order of ids doesn't matter"), "def test_ordem():\n    assert acerto([[3, 1, 2]], [[1, 2, 3]], ['x']) == {'x': 1.0}")],
     """
def acerto(achados, certos, assuntos):
    iguais = {}
    total = {}
    for a, c, s in zip(achados, certos, assuntos):
        iguais[s] = iguais.get(s, 0) + len(set(a) & set(c))
        total[s] = total.get(s, 0) + len(c)
    return {s: iguais[s] / total[s] for s in total}
""", V, PV), 10, L("Agora o assunto novo não se esconde mais na média.", "Now the new subject can't hide in the average any more."), L("Um dos testes não passou. Junte acertos e totais por assunto antes de dividir.", "One of the tests failed. Pool hits and totals by subject before dividing."), True),
  dec(L("Revisar o SQL", "Reviewing the SQL"), "experimento", cacar(L("O glossário vai para o PostgreSQL. Marque as **duas** linhas que quebram a busca ou a proteção dos dados", "The glossary is moving to PostgreSQL. Mark the **two** lines that break the search or the protection of the data"), "busca.sql", """
«-- base normalizada, distância de cosseno|-- normalised base, cosine distance»
CREATE INDEX ON glossario
USING hnsw (embedding vector_cosine_ops);

«-- a turma só vê os textos liberados para ela|-- a class only sees the texts cleared for it»
SET hnsw.ef_search = 100;
SELECT id, texto
FROM glossario
«-- WHERE turma = $2 (o filtro ficou para a tela)|-- WHERE class_id = $2 (filtering left to the screen)»
ORDER BY embedding <+> $1
LIMIT 5;
""", ["WHERE turma", "<+>"], V, PV), 10, L("O filtro de permissão volta para a consulta, e o operador passa a ser `<=>`, o do índice.", "The permission filter goes back into the query, and the operator becomes `<=>`, the index's own."), L("Procure a permissão que saiu da consulta e o operador que não é de cosseno (`<+>` é Manhattan).", "Look for the permission that left the query and the operator that isn't cosine (`<+>` is Manhattan)."), True),
  esc(L("O acervo mudou", "The collection changed"), "decisao", L("Um colega montou uma versão com índice por regiões, desenhadas **antes** dos 130 textos novos. O acerto geral dela é 88%. Separado: 97% nos antigos, 65% nos novos. A meta era 85%. A Mestra pergunta se pode publicar essa versão hoje. O que você responde?", "A colleague built a version with a region index, drawn **before** the 130 new texts. Its overall recall is 88%. Split: 97% on the old, 65% on the new. The goal was 85%. The Master asks whether to publish that version today. What do you answer?"),
    [(L("“Pode: 88% passa da meta de 85% que combinamos”", "“Yes: 88% beats the 85% goal we agreed on”"), 0, L("A média esconde que um em cada três vizinhos dos assuntos novos se perde.", "The average hides that one in three neighbours on the new subjects is missed.")),
     (L("“Ainda não: refaço as regiões com todos os textos, ou uso a busca exata, e meço por assunto”", "“Not yet: I'll redraw the regions with all the texts, or use exact search, and measure by subject”"), 15, L("O que foi aprendido com a base antiga se refaz com a base inteira, e a prova se repete.", "What was learned from the old base gets redone with the whole one, and the exam is repeated.")),
     (L("“Pode, tirando os textos novos até alguém reclamar da falta deles”", "“Yes, leaving out the new texts until someone complains”"), 0, L("Quem procurar vai receber outra coisa no lugar, sem saber que o texto existia.", "Anyone searching will get something else instead, never knowing the text existed."))], True),
 ],
}
