"""Parte 1, Traço: Primeiro traço, Réguas e Sentido."""
from conteudo import *
M = []

# ================= 01 Primeiro traço =================
M.append(missao("m01a", L("Procurar sem a palavra certa", "Searching without the right word"), "starling",
    L("Oi! Eu sou o Starling. Lá em cima voam milhares de nós, e eu nunca vi o bando inteiro. Só conheço quem está perto. Hoje chegou uma pergunta: “o que combina com **guarda-chuva**?”. Nenhum texto do nosso papel tem essa palavra. E agora?",
      "Hi! I'm Starling. Thousands of us fly up there, and I've never seen the whole flock. I only know who's near me. Today a question came in: “what goes with **umbrella**?”. No text on our paper has that word. Now what?"),
    L("Um banco de dados comum acha o que é **igual**: o nome, o número, a palavra. Um **banco vetorial** acha o que é **parecido**.\n- Antes, um programa transforma cada texto numa lista de números, chamada **vetor**.\n- Textos com sentido parecido ganham números parecidos, então ficam **perto**.\n- A pergunta também vira vetor. O banco devolve os vizinhos mais próximos dela.\nNo jogo, cada ave é um texto, e cada distância medida é um traço de tinta. Traço é trabalho.",
      "An ordinary database finds what is **equal**: the name, the number, the word. A **vector database** finds what is **similar**.\n- First, a program turns each text into a list of numbers, called a **vector**.\n- Texts with similar meaning get similar numbers, so they end up **near** each other.\n- The question becomes a vector too. The database returns its nearest neighbours.\nIn the game, each bird is a text, and each distance measured is a stroke of ink. Strokes are work."),
    [termo(L("Vetor", "Vector"), L("Uma lista de números em ordem. Aqui, ela representa um texto.", "An ordered list of numbers. Here, it represents a text.")),
     termo(L("Banco vetorial", "Vector database"), L("Banco que guarda vetores junto com os dados e responde “quais são os mais próximos deste?”.", "A database that stores vectors alongside the data and answers “which are nearest to this one?”.")),
     termo(L("Consulta", "Query"), L("A pergunta feita ao banco. Na busca vetorial, ela também é um vetor.", "The question asked of the database. In vector search, it's a vector too."))],
    [ceu(L("Meça até encontrar as **três** aves mais próximas da consulta", "Measure until you find the **three** birds nearest to the query"),
        [(58, 52, L("chuva", "rain")), (44, 58, L("nuvem", "cloud")), (66, 40, L("capa", "raincoat")), (82, 58, L("sol", "sun")), (88, 40, L("praia", "beach")), (12, 14, L("pão", "bread")), (26, 10, L("bolo", "cake")), (15, 30, L("forno", "oven")), (74, 12, L("ônibus", "bus")), (88, 18, L("carro", "car")), (12, 56, L("gato", "cat")), (52, 14, L("livro", "book"))],
        (50, 46), 3, [0, 1, 2],
        L("Chuva, nuvem e capa. Nenhuma delas tem as letras de “guarda-chuva” por inteiro, mas estão perto no papel, porque aparecem em situações parecidas. Um banco vetorial faz isso com milhões de textos.",
          "Rain, cloud and raincoat. None of them contains the word “umbrella”, yet they're near it on the paper, because they show up in similar situations. A vector database does this with millions of texts."),
        [L("Toque nas aves que parecem mais perto da vermelha. A distância aparece no caderno.", "Tap the birds that look nearest to the red one. The distance shows up in the notebook."), L("O caderno marca com ● as três menores distâncias que você já mediu. Meça as que estão logo em volta da consulta.", "The notebook marks with ● the three smallest distances you've measured so far. Measure the ones right around the query.")],
        max=6, nomeConsulta=L("guarda-chuva", "umbrella"), porqueFalta=L("Ainda há uma ave não medida mais perto do que as suas três.", "There's still an unmeasured bird nearer than your three."), porqueDemais=L("Medir tudo sempre acha a resposta, mas custa um traço por ave.", "Measuring everything always finds the answer, but costs one stroke per bird.")),
     escolha(L("O glossário tem o texto “Fadiga de alarme: quando há avisos falsos demais”. Qual busca acha esse texto com a pergunta “cansei de notificação à toa”?", "The glossary has the text “Alarm fatigue: when there are too many false alarms”. Which search finds it from the question “I'm sick of pointless notifications”?"),
        [(L("A que procura as palavras da pergunta dentro dos textos", "The one that looks for the question's words inside the texts"), False, L("“Cansei”, “notificação” e “à toa” não aparecem no texto. A busca por palavra volta vazia.", "“Sick”, “pointless” and “notifications” aren't in the text. Word search comes back empty.")),
         (L("A que compara o vetor da pergunta com o vetor de cada texto", "The one that compares the question's vector with each text's vector"), True, L("As palavras são outras, o assunto é o mesmo. Os vetores tendem a ficar próximos.", "The words differ, the subject is the same. The vectors tend to be close.")),
         (L("A que ordena os textos do glossário pela data de criação", "The one that sorts the glossary's texts by creation date"), False, L("A data não diz nada sobre o assunto do texto.", "The date says nothing about what the text is about."))],
        L("Busca por palavra compara letras. Busca vetorial compara posições. Mais adiante você vai ver que cada uma acerta onde a outra falha, e que dá para usar as duas.",
          "Word search compares letters. Vector search compares positions. Later you'll see that each succeeds where the other fails, and that you can use both."),
        [L("Procure uma palavra que esteja na pergunta e também no texto.", "Look for a word that's both in the question and in the text."), L("Se não há palavra em comum, o que ainda pode ser parecido?", "If there's no word in common, what can still be similar?")])],
    escolha(L("Em qual destes pedidos um banco vetorial ajuda mais que um banco comum?", "For which of these requests does a vector database help more than an ordinary one?"),
        [(L("Mostrar o pedido de número 48.213", "Show order number 48,213"), False, L("É busca exata: existe um pedido com esse número ou não existe.", "That's exact lookup: an order with that number either exists or it doesn't.")),
         (L("Somar as vendas do mês de março", "Add up the sales for March"), False, L("É conta sobre linhas e colunas. Um banco comum faz isso muito bem.", "That's arithmetic over rows and columns. An ordinary database does it very well.")),
         (L("Achar fotos parecidas com esta aqui", "Find photos similar to this one"), True, L("Foto também vira vetor. “Parecida” é uma pergunta de distância.", "Photos become vectors too. “Similar” is a question about distance."))],
        L("Se a pergunta tem uma resposta exata, use o banco comum. Se a pergunta é “o que se parece com isto?”, a resposta é uma questão de distância.", "If the question has an exact answer, use an ordinary database. If it's “what looks like this?”, the answer is a matter of distance."),
        [L("Procure o pedido que não tem um valor exato para comparar.", "Look for the request with no exact value to compare."), L("Qual deles usa a ideia de “parecido”?", "Which one uses the idea of “similar”?")]),
    L("Banco comum responde “qual é igual?”. Banco vetorial responde “quais estão mais perto?”.", "An ordinary database answers “which one is equal?”. A vector database answers “which ones are nearest?”."),
    [escolha(L("O que um banco vetorial guarda para conseguir achar textos parecidos?", "What does a vector database store so it can find similar texts?"),
        [(L("Uma lista de sinônimos para cada palavra do texto", "A list of synonyms for each word in the text"), False, L("Ninguém escreve sinônimos. A semelhança vem dos números.", "Nobody writes synonyms. Similarity comes from the numbers.")),
         (L("Uma cópia do texto em todos os idiomas conhecidos", "A copy of the text in every known language"), False, L("O texto pode ir junto, mas não é ele que se compara.", "The text can come along, but it isn't what gets compared.")),
         (L("Uma lista de números que representa cada texto", "A list of numbers that represents each text"), True, L("É o vetor. Com ele, semelhança vira distância.", "That's the vector. With it, similarity becomes distance."))],
        L("Texto vira vetor, a pergunta vira vetor, e o banco mede quem está perto.", "Text becomes a vector, the question becomes a vector, and the database measures who's near."),
        [L("Pense no que dá para medir com régua.", "Think about what a ruler can measure."), L("Distância se mede entre números.", "Distance is measured between numbers.")])]))

M.append(missao("m01b", L("O endereço da ave", "The bird's address"), "garca",
    L("Sou a Mestra Garça. Antes de pintar, eu meço. No papel, cada ave tem um endereço de dois números: quanto para o lado e quanto para cima. Os vetores de texto têm **384** números, e a conta é a mesma. Aprenda com dois e o resto é só repetição.",
      "I'm Master Heron. Before I paint, I measure. On paper, each bird has an address made of two numbers: how far across and how far up. The text vectors have **384** numbers, and the arithmetic is the same. Learn it with two; the rest is repetition."),
    L("Cada número do vetor é uma **coordenada**, e a quantidade de números é a **dimensão**.\nPara medir a distância em linha reta entre dois vetores:\n- subtraia número a número;\n- eleve cada diferença ao quadrado;\n- some tudo e tire a raiz.\nCom 2 números é o teorema de Pitágoras. Com 384, são 384 parcelas na soma, e só.",
      "Each number in the vector is a **coordinate**, and how many there are is the **dimension**.\nTo measure the straight-line distance between two vectors:\n- subtract number by number;\n- square each difference;\n- add it all up and take the square root.\nWith 2 numbers it's Pythagoras. With 384, the sum has 384 terms, and that's it."),
    [termo(L("Coordenada", "Coordinate"), L("Um dos números do vetor. Em vetores de texto, um número sozinho quase nunca tem um significado claro.", "One of the vector's numbers. In text vectors, a single number rarely has a clear meaning.")),
     termo(L("Dimensão", "Dimension"), L("Quantos números o vetor tem.", "How many numbers the vector has.")),
     termo(L("Distância euclidiana", "Euclidean distance"), L("A distância em linha reta. Também chamada de L2.", "The straight-line distance. Also called L2."))],
    [numero(L("Uma ave está em (1, 2) e outra em (4, 6). Qual é a distância em linha reta?", "One bird is at (1, 2) and another at (4, 6). What is the straight-line distance?"), 5,
        L("As diferenças são 3 e 4. Os quadrados são 9 e 16, a soma é 25 e a raiz é 5.", "The differences are 3 and 4. The squares are 9 and 16, the sum is 25 and the root is 5."),
        [L("Primeiro ache as duas diferenças: para o lado e para cima.", "First find the two differences: across and up."), L("Some 3 × 3 com 4 × 4. Que número vezes ele mesmo dá esse total?", "Add 3 × 3 and 4 × 4. Which number times itself gives that total?")]),
     python(L("Escreva a distância euclidiana para vetores com qualquer quantidade de números", "Write Euclidean distance for vectors of any size"), "regua.py", """
import numpy as np

def distancia(a, b):
    «# a e b são vetores do NumPy|# a and b are NumPy vectors»
    diferenca = a - b
    return 0
""", [caso(L("A conta feita à mão: (1, 2) e (4, 6)", "The one done by hand: (1, 2) and (4, 6)"), "import numpy as np\ndef test_mao():\n    assert round(float(distancia(np.array([1, 2]), np.array([4, 6]))), 6) == 5"),
      caso(L("Um vetor até ele mesmo dá zero", "A vector to itself gives zero"), "import numpy as np\ndef test_igual():\n    a = np.array([0.3, 0.1, 0.9])\n    assert float(distancia(a, a)) == 0"),
      caso(L("384 números de uma vez", "384 numbers at once"), "import numpy as np\ndef test_longe():\n    assert round(float(distancia(np.zeros(384), np.ones(384))), 3) == 19.596", porque=L("São 384 diferenças iguais a 1. A soma dá 384, e a raiz de 384 é perto de 19,6.", "There are 384 differences equal to 1. They add to 384, whose root is about 19.6."))],
     """
import numpy as np

def distancia(a, b):
    diferenca = a - b
    return np.sqrt(np.sum(diferenca ** 2))
""", L("O NumPy faz a conta em todos os números de uma vez, sem laço. A mesma linha serve para 2 ou para 384 dimensões.", "NumPy does the arithmetic on every number at once, with no loop. The same line works for 2 or 384 dimensions."),
     [L("`diferenca ** 2` eleva todos os números ao quadrado de uma vez.", "`diferenca ** 2` squares every number at once."), L("Some com `np.sum(...)` e passe o resultado por `np.sqrt(...)`.", "Add with `np.sum(...)` and pass the result through `np.sqrt(...)`.")])],
    escolha(L("Um banco guarda vetores de 384 números. Alguém tenta consultar com um vetor de 768. O que acontece?", "A database stores vectors of 384 numbers. Someone queries it with a vector of 768. What happens?"),
        [(L("Dá erro: não dá para subtrair número a número", "It fails: you can't subtract number by number"), True, L("A quantidade de números precisa ser igual. Vetor com outra quantidade quase sempre quer dizer outro modelo.", "The sizes must match. A vector of another size almost always means another model.")),
         (L("Funciona, porém a resposta demora o dobro do tempo", "It works, but the answer takes twice as long"), False, L("Não há o que fazer com os 384 números que sobram.", "There's nothing to do with the 384 leftover numbers.")),
         (L("Funciona, e a resposta fica mais precisa que antes", "It works, and the answer is more precise than before"), False, L("Mais números de um lado só não têm com o que ser comparados.", "Extra numbers on one side only have nothing to be compared with."))],
        L("Todo vetor de uma coleção tem a mesma dimensão, e a consulta também. Bancos vetoriais pedem esse número quando você cria a coluna: `vector(384)`.", "Every vector in a collection has the same dimension, and so does the query. Vector databases ask for that number when you create the column: `vector(384)`."),
        [L("Tente fazer a primeira etapa da conta: subtrair número a número.", "Try the first step of the arithmetic: subtract number by number."), L("O que subtrair do número 385?", "What would you subtract from number 385?")]),
    L("Distância é subtrair, elevar, somar e tirar a raiz. Funciona para qualquer dimensão, desde que seja a mesma dos dois lados.", "Distance is subtract, square, add, root. It works for any dimension, as long as both sides have the same one."),
    [escolha(L("Num vetor de texto com 384 números, o que significa o número da posição 17?", "In a text vector with 384 numbers, what does the number at position 17 mean?"),
        [(L("A quantidade de vezes que a palavra 17 aparece", "How many times word 17 appears"), False, L("Isso é contagem de palavras, outro tipo de representação.", "That's word counting, another kind of representation.")),
         (L("Sozinho, quase nada que dê para explicar", "On its own, almost nothing you could explain"), True, L("O sentido está no conjunto. É por isso que se compara o vetor inteiro.", "The meaning is in the whole. That's why you compare the entire vector.")),
         (L("A posição do texto na fila de cadastro", "The text's place in the sign-up queue"), False, L("O vetor vem do conteúdo do texto, não da ordem de entrada.", "The vector comes from the text's content, not its arrival order."))],
        L("Coordenadas de texto não têm rótulo. O que vale é a posição do conjunto em relação aos outros.", "Text coordinates have no label. What counts is where the whole sits relative to the others."),
        [L("Quem escolheu os números foi um modelo, não uma pessoa.", "A model chose the numbers, not a person."), L("A distância usa quantos números ao mesmo tempo?", "How many numbers does distance use at once?")])]))

M.append(missao("m01c", L("Perto não é verdade", "Near isn't true"), "tico",
    L("Eu sou o Tico, o mais rápido da região! Perguntei ao banco qual é a “receita de bolo de chocolate”. Ele respondeu na hora: **Brinde**, com 0,70 de distância. Respondeu, então é isso, né? Vou publicar!",
      "I'm Tico, the fastest around! I asked the database for a “chocolate cake recipe”. It answered right away: **Freebie**, at a distance of 0.70. It answered, so that must be it, right? I'll publish it!"),
    L("O banco **sempre** devolve os mais próximos, mesmo quando nada serve. Ele responde “o menos longe”, e não “o certo”.\n- Perto quer dizer parecido **para o modelo** que criou os vetores.\n- Não quer dizer verdadeiro, atual, completo nem bom.\n- Um **corte** de distância ajuda a dizer “não achei”. O valor do corte se descobre com exemplos, e muda de modelo para modelo.",
      "The database **always** returns the nearest ones, even when nothing fits. It answers “the least far”, not “the right one”.\n- Near means similar **according to the model** that made the vectors.\n- It doesn't mean true, current, complete or good.\n- A distance **cutoff** helps it say “not found”. You find the cutoff by testing examples, and it changes from model to model."),
    [termo(L("Os k mais próximos", "Top k"), L("A lista com as k menores distâncias. O k é você quem escolhe.", "The list with the k smallest distances. You choose k.")),
     termo(L("Busca exata", "Exact search"), L("Medir todos os textos e ordenar. Lenta, mas nunca perde um vizinho. É a referência para julgar os atalhos.", "Measuring every text and sorting. Slow, but it never misses a neighbour. It's the reference for judging shortcuts.")),
     termo(L("Corte", "Cutoff"), L("A maior distância que você aceita como resposta.", "The largest distance you accept as an answer."))],
    [classificar(L("O que a lista de vizinhos garante sobre cada resultado?", "What does the neighbour list guarantee about each result?"),
        [("sim", L("Garante", "Guaranteed")), ("nao", L("Não garante", "Not guaranteed"))],
        [(L("Está entre as menores distâncias, na busca exata", "It's among the smallest distances, in exact search"), "sim"), (L("O que o texto diz é verdade", "What the text says is true"), "nao"), (L("Foi comparado com a mesma régua dos outros", "It was compared with the same ruler as the others"), "sim"), (L("Responde à pergunta de quem procurou", "It answers the searcher's question"), "nao"), (L("Ainda está atualizado", "It's still up to date"), "nao")],
        L("A busca garante a conta. Verdade, utilidade e validade são trabalho de quem escolhe os textos e confere as respostas.", "Search guarantees the arithmetic. Truth, usefulness and freshness are the job of whoever picks the texts and checks the answers."),
        [L("O banco só conhece números. O que dá para saber só com eles?", "The database only knows numbers. What can you tell from those alone?"), L("Se a frase fala de distância, é conta. Se fala do mundo, não é.", "If the sentence is about distance, it's arithmetic. If it's about the world, it isn't.")]),
     python(L("Escreva a busca exata: devolva as posições dos `k` mais próximos, do mais perto ao mais longe", "Write exact search: return the positions of the `k` nearest, closest first"), "busca.py", """
import numpy as np

def buscar(consulta, base, k):
    «# base: uma linha por texto. axis=1 soma dentro de cada linha|# base: one row per text. axis=1 adds within each row»
    distancias = np.sqrt(np.sum((base - consulta) ** 2, axis=1))
    return []
""", [caso(L("Os dois mais próximos, em ordem", "The two nearest, in order"), "import numpy as np\ndef test_ordem():\n    base = np.array([[9.0, 9.0], [1.0, 0.0], [3.0, 0.0], [0.0, 0.5]])\n    assert [int(i) for i in buscar(np.array([0.0, 0.0]), base, 2)] == [3, 1]", porque=L("A posição 3 está a 0,5 e a posição 1 está a 1,0. Devolva as **posições**, não as distâncias.", "Position 3 is at 0.5 and position 1 at 1.0. Return the **positions**, not the distances.")),
      caso(L("Funciona com 384 dimensões", "Works with 384 dimensions"), "import numpy as np\ndef test_longe():\n    base = np.random.default_rng(1).normal(size=(200, 384))\n    assert int(buscar(base[42], base, 5)[0]) == 42 and len(buscar(base[42], base, 5)) == 5"),
      caso(L("Sempre devolve k, mesmo se tudo estiver longe", "Always returns k, even if everything is far"), "import numpy as np\ndef test_sempre():\n    assert len(buscar(np.array([999.0, 999.0]), np.zeros((4, 2)), 3)) == 3")],
     """
import numpy as np

def buscar(consulta, base, k):
    distancias = np.sqrt(np.sum((base - consulta) ** 2, axis=1))
    return np.argsort(distancias)[:k]
""", L("Quatro linhas, e você tem uma busca vetorial de verdade. Para alguns milhares de textos, isso já basta. O resto do curso existe porque, com milhões, medir tudo custa caro.", "Four lines, and you have a real vector search. For a few thousand texts, this is already enough. The rest of the course exists because, with millions, measuring everything gets expensive."),
     [L("`np.argsort(distancias)` devolve as posições em ordem crescente de distância.", "`np.argsort(distancias)` returns the positions in increasing order of distance."), L("Pegue só as primeiras com `[:k]`.", "Take only the first ones with `[:k]`.")])],
    escolha(L("Perguntaram: “o modelo decorou os dados de treino”. Estes são os cinco mais próximos no nosso glossário, medidos de verdade. O que dá para concluir?", "Someone asked: “the model memorised the training data”. These are the five nearest in our glossary, really measured. What can you conclude?"),
        [(L("O primeiro lugar é a resposta, porque tem a menor distância", "First place is the answer, because it has the smallest distance"), False, L("Taxa de aprendizado é o tamanho do passo de cada atualização. Não tem a ver com decorar.", "Learning rate is the size of each update step. It has nothing to do with memorising.")),
         (L("O melhor texto apareceu em quinto, então vale ler a lista", "The best text came fifth, so the list is worth reading"), True, L("Sobreajuste é exatamente isso: ir bem no treino e mal em dados novos. A menor distância não foi a melhor resposta.", "Overfitting is exactly that: doing well in training and badly on new data. The smallest distance wasn't the best answer.")),
         (L("A conta saiu errada, porque o melhor texto devia ser o primeiro", "The arithmetic is wrong, because the best text should be first"), False, L("A conta está certa. O que falhou foi a representação: para este modelo, os outros se parecem mais.", "The arithmetic is right. What fell short was the representation: to this model, the others look more alike."))],
        L("Proximidade é uma boa pista, e só. Por isso se pedem vários vizinhos, e alguém (ou outro programa) confere a lista.", "Nearness is a good clue, nothing more. That's why you ask for several neighbours and have someone (or another program) check the list."),
        [L("Leia as cinco definições e procure a que fala de decorar.", "Read the five definitions and look for the one about memorising."), L("Ir bem no treino e mal em dados novos: em que lugar está?", "Doing well in training and badly on new data: which place is it in?")],
        achados("O modelo decorou os dados de treino", 5)),
    L("O banco sempre responde. Perto é uma pista, não uma prova: peça vários, use um corte e confira.", "The database always answers. Near is a clue, not proof: ask for several, use a cutoff, and check."),
    [escolha(L("Uma busca por “receita de bolo” num glossário de informática devolveu cinco textos. Por quê?", "A search for “cake recipe” in a computing glossary returned five texts. Why?"),
        [(L("Porque o glossário tem cinco receitas escondidas", "Because the glossary has five hidden recipes"), False, L("Não tem nenhuma. O banco não sabe disso.", "It has none. The database doesn't know that.")),
         (L("Porque o banco devolve os menos distantes, sirvam ou não", "Because the database returns the least distant, useful or not"), True, L("Pediram cinco, ele dá cinco.", "You asked for five, it gives five.")),
         (L("Porque o vetor da pergunta ficou com números a menos", "Because the question's vector came out short of numbers"), False, L("Com números a menos, a conta nem acontece.", "Short of numbers, the arithmetic doesn't even happen."))],
        L("Sem corte, a busca vetorial nunca diz “não achei”.", "Without a cutoff, vector search never says “not found”."),
        [L("O que o banco faz quando nada combina?", "What does the database do when nothing matches?"), L("Ele ordena por distância e corta em k.", "It sorts by distance and cuts at k.")])], desafio=True))

# ================= 02 Réguas =================
M.append(missao("m02a", L("Voar ou andar pelas ruas", "Flying or walking the streets"), "tico",
    L("Eu voo em linha reta. O carteiro, coitado, anda pelas ruas: vai até a esquina e vira. Medimos o mesmo bando e brigamos, porque o vizinho mais próximo dele não é o meu. Alguém errou a conta!",
      "I fly in a straight line. The postman, poor thing, walks the streets: to the corner, then turn. We measured the same flock and argued, because his nearest neighbour isn't mine. Somebody got it wrong!"),
    L("Ninguém errou. Cada um usou uma **régua** diferente.\n- **Euclidiana (L2):** em linha reta. Uma diferença grande pesa muito, porque é elevada ao quadrado.\n- **Manhattan (L1):** soma das diferenças, como quem anda por quarteirões. Todas pesam por igual.\nTrocar a régua pode trocar o vizinho. Por isso a régua se escolhe antes, e fica anotada.",
      "Nobody got it wrong. Each used a different **ruler**.\n- **Euclidean (L2):** a straight line. A large difference weighs a lot, because it's squared.\n- **Manhattan (L1):** the sum of the differences, like walking city blocks. They all weigh the same.\nChanging the ruler can change the neighbour. So you choose the ruler first, and write it down."),
    [termo(L("Medida de distância", "Distance measure"), L("A regra que transforma dois vetores em um número: quanto menor, mais perto.", "The rule that turns two vectors into one number: the smaller, the nearer.")),
     termo(L("Distância Manhattan (L1)", "Manhattan distance (L1)"), L("A soma dos tamanhos das diferenças, sem elevar ao quadrado.", "The sum of the sizes of the differences, with no squaring."))],
    [numero(L("Da consulta até a ave são 6 para o lado e 8 para cima. Qual é a distância Manhattan?", "From the query to the bird it's 6 across and 8 up. What is the Manhattan distance?"), 14,
        L("6 + 8 = 14. Em linha reta seriam 10. As duas contas estão certas; elas respondem a perguntas diferentes.", "6 + 8 = 14. In a straight line it would be 10. Both are right; they answer different questions."),
        [L("Ande até a esquina e depois suba.", "Walk to the corner, then go up."), L("É só somar os dois pedaços.", "Just add the two pieces.")]),
     ceu(L("Agora a régua é a Manhattan. Ache as **duas** vizinhas da consulta em no máximo 5 traços", "Now the ruler is Manhattan. Find the query's **two** neighbours in at most 5 strokes"),
        [(68, 53, "A"), (50, 60, "B"), (20, 35, "C"), (68, 17, "D"), (50, 8, "E"), (30, 53, "F"), (86, 35, "G"), (12, 60, "H")], (50, 35), 2, [1, 4],
        L("B e E, a 25 e 27 quarteirões. Em linha reta, cinco delas ficariam quase empatadas, entre 25 e 27. Pelas ruas, as da diagonal pagam os dois lados: A e D ficam a 36.", "B and E, at 25 and 27 blocks. In a straight line five of them would nearly tie, between 25 and 27. By street, the diagonal ones pay for both sides: A and D are at 36."),
        [L("O traço faz uma curva: para o lado e depois para cima. Diagonal custa os dois.", "The stroke turns a corner: across, then up. Diagonals pay for both."), L("Procure as aves que estão quase na mesma linha ou na mesma coluna da consulta.", "Look for birds almost in the same row or column as the query.")],
        medida="l1", max=5, porqueFalta=L("Há uma ave na mesma coluna ou na mesma linha da consulta que você ainda não mediu.", "There's a bird in the query's row or column you haven't measured yet."))],
    escolha(L("Em 50 medidas de duas máquinas, uma difere só em um sensor, e difere muito: 10. A outra difere em 25 sensores, 1 em cada. Qual parece mais distante da normal?", "Across 50 sensor readings, one machine differs from normal in a single sensor, by a lot: 10. Another differs in 25 sensors, by 1 each. Which looks farther from normal?"),
        [(L("A primeira, nas duas réguas, porque 10 é o maior desvio de todos eles", "The first, on both rulers, because 10 is the largest deviation of all"), False, L("Na Manhattan são 10 contra 25: a segunda está mais longe.", "On Manhattan it's 10 against 25: the second is farther.")),
         (L("A segunda, nas duas réguas, porque muda mais sensores", "The second, on both rulers, because more sensors changed"), False, L("Na euclidiana são 10 contra 5: a primeira está mais longe.", "On Euclidean it's 10 against 5: the first is farther.")),
         (L("Depende: a euclidiana diz a primeira, a Manhattan diz a segunda", "It depends: Euclidean says the first, Manhattan says the second"), True, L("L2: raiz de 100 = 10 contra raiz de 25 = 5. L1: 10 contra 25. A ordem se inverte.", "L2: root of 100 = 10 against root of 25 = 5. L1: 10 against 25. The order flips."))],
        L("L2 grita com um desvio grande. L1 soma muitos desvios pequenos. Qual importa mais depende do problema, e não da matemática.", "L2 shouts about one big deviation. L1 adds up many small ones. Which matters more depends on the problem, not the maths."),
        [L("Faça as duas contas para cada máquina.", "Do both calculations for each machine."), L("L2 da segunda: raiz de 25 × 1. L1 da segunda: 25 × 1.", "L2 for the second: root of 25 × 1. L1 for the second: 25 × 1.")]),
    L("Outra régua, outro vizinho. Escolha a medida pelo que a diferença significa no seu dado, antes de ver o resultado.", "Another ruler, another neighbour. Choose the measure from what a difference means in your data, before seeing the result."),
    [escolha(L("Duas pessoas buscam no mesmo banco e recebem vizinhos diferentes. Qual é a primeira coisa a comparar?", "Two people search the same database and get different neighbours. What should they compare first?"),
        [(L("A velocidade da internet de cada uma", "Each one's internet speed"), False, L("Muda a demora, não a resposta.", "It changes the wait, not the answer.")),
         (L("A medida de distância usada em cada busca", "The distance measure used in each search"), True, L("Com réguas diferentes, vizinhos diferentes são esperados.", "With different rulers, different neighbours are expected.")),
         (L("O tamanho da tela em que viram a lista", "The size of the screen showing the list"), False, L("A tela não entra na conta.", "The screen isn't part of the arithmetic."))],
        L("“Perto, medido como?” é a pergunta que o Starling sempre faz.", "“Near, measured how?” is the question Starling always asks."),
        [L("O que transforma dois vetores em um número?", "What turns two vectors into one number?"), L("A régua.", "The ruler.")])]))

M.append(missao("m02b", L("A direção do voo", "The direction of flight"), "starling",
    L("Dois textos falam de chuva. Um é um bilhete, o outro é um livro. Em alguns modelos, o vetor do livro fica mais **comprido**, e a régua reta diz que eles estão longe. Mas os dois apontam para o mesmo lado! Às vezes o que interessa é para onde a gente voa.",
      "Two texts talk about rain. One is a note, the other a book. In some models the book's vector comes out **longer**, and the straight ruler says they're far apart. But both point the same way! Sometimes what matters is where we're heading."),
    L("O **cosseno** olha o ângulo entre dois vetores e ignora o comprimento.\n- Mesma direção: cosseno 1. Ângulo reto: 0. Sentido contrário: −1.\n- A **distância de cosseno** é 1 menos o cosseno: 0 quer dizer mesma direção.\n- A conta: multiplique número a número e some (**produto interno**), depois divida pelos dois comprimentos.",
      "**Cosine** looks at the angle between two vectors and ignores their length.\n- Same direction: cosine 1. Right angle: 0. Opposite: −1.\n- **Cosine distance** is 1 minus the cosine: 0 means same direction.\n- The arithmetic: multiply number by number and add (**inner product**), then divide by both lengths."),
    [termo(L("Produto interno", "Inner product"), L("Multiplicar os vetores número a número e somar. Quanto maior, mais parecidos, mas o comprimento influencia.", "Multiplying the vectors number by number and adding. The larger, the more alike, but length has a say.")),
     termo(L("Distância de cosseno", "Cosine distance"), L("1 menos o cosseno do ângulo. Vai de 0 (mesma direção) a 2 (sentido contrário).", "1 minus the cosine of the angle. Runs from 0 (same direction) to 2 (opposite)."))],
    [ceu(L("Os traços saem do canto. Com a distância de **cosseno**, ache as **duas** vizinhas em até 4 medidas", "The lines start at the corner. With **cosine** distance, find the **two** neighbours in at most 4 measurements"),
        [(85, 57, "A"), (33, 30, "B"), (52, 20, "C"), (20, 45, "D"), (88, 24, "E"), (30, 11, "F"), (16, 11, "G"), (45, 62, "H")], (42, 28), 2, [0, 6],
        L("A e G. A está longe e G está pertinho do canto, mas as duas apontam quase para o mesmo lado da consulta. B e C pareciam mais próximas no papel, e perderam: o ângulo delas é maior.", "A and G. A is far out and G sits near the corner, yet both point almost the same way as the query. B and C looked closer on paper and lost: their angle is larger."),
        [L("Esqueça a distância no papel. Compare a inclinação dos riscos que saem do canto.", "Forget distance on the paper. Compare the slant of the lines leaving the corner."), L("Procure os riscos quase por cima do risco vermelho, curtos ou compridos.", "Look for lines almost on top of the red one, short or long.")],
        medida="cos", max=4, eixos=True, porqueFalta=L("Há um risco mais alinhado com o da consulta, mesmo que a ave esteja longe dela.", "There's a line better aligned with the query's, even if the bird is far from it.")),
     python(L("Escreva a distância de cosseno", "Write cosine distance"), "cosseno.py", """
import numpy as np

def distancia_cosseno(a, b):
    produto = np.dot(a, b)
    «# np.linalg.norm(a) dá o comprimento de a|# np.linalg.norm(a) gives the length of a»
    return 1 - produto
""", [caso(L("Mesma direção, comprimentos diferentes: zero", "Same direction, different lengths: zero"), "import numpy as np\ndef test_direcao():\n    assert abs(float(distancia_cosseno(np.array([1.0, 2.0]), np.array([10.0, 20.0])))) < 0.000001", porque=L("(10, 20) é (1, 2) esticado dez vezes. Divida o produto pelos **dois** comprimentos.", "(10, 20) is (1, 2) stretched ten times. Divide the product by **both** lengths.")),
      caso(L("Ângulo reto: um", "Right angle: one"), "import numpy as np\ndef test_reta():\n    assert float(distancia_cosseno(np.array([3.0, 0.0]), np.array([0.0, 5.0]))) == 1"),
      caso(L("Sentido contrário: dois", "Opposite: two"), "import numpy as np\ndef test_volta():\n    assert round(float(distancia_cosseno(np.array([2.0, 1.0]), np.array([-4.0, -2.0]))), 6) == 2")],
     """
import numpy as np

def distancia_cosseno(a, b):
    produto = np.dot(a, b)
    return 1 - produto / (np.linalg.norm(a) * np.linalg.norm(b))
""", L("Dividir pelos comprimentos é o que tira o comprimento da conversa. Sobra só o ângulo.", "Dividing by the lengths is what takes size out of the conversation. Only the angle is left."),
     [L("O produto interno cresce com o comprimento. O que falta para cancelar isso?", "The inner product grows with length. What's missing to cancel that?"), L("Divida por `np.linalg.norm(a) * np.linalg.norm(b)` antes de subtrair de 1.", "Divide by `np.linalg.norm(a) * np.linalg.norm(b)` before subtracting from 1.")])],
    escolha(L("Uma loja descreve clientes por quantas unidades compraram de cada produto. Ana comprou 1 pão e 1 café. Beto comprou 50 pães e 50 cafés. Para achar **gostos** parecidos, qual medida serve?", "A shop describes customers by how many units of each product they bought. Ana bought 1 loaf and 1 coffee. Beto bought 50 loaves and 50 coffees. To find similar **tastes**, which measure fits?"),
        [(L("Cosseno, porque compara a proporção e não a quantidade", "Cosine, because it compares proportions, not amounts"), True, L("Os dois compram meio a meio. O ângulo entre eles é zero.", "Both buy half and half. The angle between them is zero.")),
         (L("Euclidiana, porque considera toda a diferença de compras", "Euclidean, because it counts the full difference in purchases"), False, L("Ela diria que Ana e Beto são opostos, só porque ele compra mais.", "It would call Ana and Beto opposites, just because he buys more.")),
         (L("Manhattan, porque soma as unidades de cada produto", "Manhattan, because it adds up the units of each product"), False, L("Também mede quantidade: 49 + 49 = 98 de distância.", "It also measures amounts: 49 + 49 = 98 of distance."))],
        L("Se a pergunta fosse “quem gasta parecido?”, a quantidade importaria e o cosseno seria a escolha ruim. A pergunta escolhe a régua.", "If the question were “who spends alike?”, amounts would matter and cosine would be the poor choice. The question picks the ruler."),
        [L("Pense nos vetores (1, 1) e (50, 50). Para onde apontam?", "Think of the vectors (1, 1) and (50, 50). Where do they point?"), L("Gosto é proporção. Qual régua ignora o comprimento?", "Taste is proportion. Which ruler ignores length?")]),
    L("Cosseno compara direção; euclidiana compara posição. Se o comprimento do vetor não significa nada para você, use o cosseno.", "Cosine compares direction; Euclidean compares position. If the vector's length means nothing to you, use cosine."),
    [escolha(L("Você dobra todos os números de um vetor. O que acontece com a distância de cosseno até os outros?", "You double every number in a vector. What happens to its cosine distance to the others?"),
        [(L("Dobra também", "It doubles too"), False, L("O comprimento dobra, e a divisão cancela.", "The length doubles, and the division cancels it.")),
         (L("Cai pela metade", "It halves"), False, L("O ângulo continua o mesmo.", "The angle stays the same.")),
         (L("Não muda", "It doesn't change"), True, L("A direção é a mesma, então o ângulo é o mesmo.", "The direction is the same, so the angle is the same."))],
        L("Esticar não muda a direção.", "Stretching doesn't change direction."),
        [L("Desenhe o risco do canto até o ponto e estique.", "Draw the line from the corner to the point and stretch it."), L("O ângulo mudou?", "Did the angle change?")])]))

M.append(missao("m02c", L("Todos com o mesmo comprimento", "All the same length"), "garca",
    L("Há um gesto que resolve metade das brigas entre réguas: deixar todos os vetores com comprimento **1** antes de guardar. Chama-se normalizar. Depois disso, três réguas que discordavam passam a dar a mesma ordem. Veja com os seus olhos, e depois desconfie: vale só com todos normalizados.",
      "One gesture settles half the arguments between rulers: give every vector a length of **1** before storing it. It's called normalising. After that, three rulers that disagreed start giving the same order. See it for yourself, then stay wary: it only holds when they're all normalised."),
    L("**Normalizar** é dividir o vetor pelo próprio comprimento. A direção fica, o comprimento vira 1.\nCom todos normalizados:\n- cosseno e produto interno viram a mesma conta;\n- a distância euclidiana ao quadrado é igual a 2 vezes a distância de cosseno;\n- as três dão **os mesmos vizinhos, na mesma ordem**.\nNo pgvector, a régua aparece na consulta e no índice. Se não forem a mesma, o índice não é usado.",
      "To **normalise** is to divide the vector by its own length. The direction stays, the length becomes 1.\nWith everything normalised:\n- cosine and inner product become the same calculation;\n- squared Euclidean distance equals twice the cosine distance;\n- all three give **the same neighbours, in the same order**.\nIn pgvector, the ruler appears in the query and in the index. If they don't match, the index isn't used."),
    [termo(L("Normalizar", "Normalise"), L("Dividir o vetor pelo seu comprimento, para que ele passe a medir 1.", "Dividing a vector by its length, so that it measures 1.")),
     termo("pgvector", L("Extensão aberta do PostgreSQL que guarda vetores e busca por distância. Os exemplos em SQL do jogo usam ela.", "An open PostgreSQL extension that stores vectors and searches by distance. The game's SQL examples use it.")),
     termo(L("Índice", "Index"), L("Um atalho que o banco monta antes, para não medir todos os textos a cada busca. `hnsw` é um tipo de índice, e a Parte 3 mostra como ele funciona.", "A shortcut the database builds beforehand, so it doesn't measure every text on each search. `hnsw` is one kind; Part 3 shows how it works."))],
    [python(L("Normalize uma tabela inteira: cada linha é um vetor", "Normalise a whole table: each row is a vector"), "normalizar.py", """
import numpy as np

def normalizar(base):
    «# um comprimento por linha; keepdims mantém a forma de coluna|# one length per row; keepdims keeps the column shape»
    tamanhos = np.linalg.norm(base, axis=1, keepdims=True)
    return base
""", [caso(L("(3, 4) vira (0,6; 0,8)", "(3, 4) becomes (0.6, 0.8)"), "import numpy as np\ndef test_mao():\n    assert np.allclose(normalizar(np.array([[3.0, 4.0]])), [[0.6, 0.8]])"),
      caso(L("Toda linha passa a medir 1", "Every row now measures 1"), "import numpy as np\ndef test_um():\n    base = np.random.default_rng(2).normal(size=(50, 384)) * 7\n    assert np.allclose(np.linalg.norm(normalizar(base), axis=1), 1)"),
      caso(L("L2 e cosseno dão a mesma ordem depois disso", "L2 and cosine give the same order afterwards"), "import numpy as np\ndef test_ordem():\n    base = normalizar(np.random.default_rng(3).normal(size=(80, 16)) * np.arange(1, 81)[:, None])\n    q = base[0]\n    assert np.linalg.norm(base - q, axis=1)[1:].argsort().tolist() == (1 - base @ q)[1:].argsort().tolist()", porque=L("Se alguma linha não mede 1, a ordem das duas réguas pode discordar.", "If any row doesn't measure 1, the two rulers' orders can disagree."))],
     """
import numpy as np

def normalizar(base):
    tamanhos = np.linalg.norm(base, axis=1, keepdims=True)
    return base / tamanhos
""", L("Os vetores do nosso glossário já vêm normalizados. Muitos modelos fazem isso, outros não: confira em vez de supor.", "Our glossary's vectors already come normalised. Many models do that, others don't: check instead of assuming."),
     [L("Os comprimentos já estão prontos em `tamanhos`, um por linha.", "The lengths are ready in `tamanhos`, one per row."), L("Divida a tabela por eles: `base / tamanhos`.", "Divide the table by them: `base / tamanhos`.")]),
     cacar(L("O índice foi criado, mas a busca continua lendo a tabela inteira. Marque a linha da **consulta** que não combina com o índice", "The index was created, but the search still reads the whole table. Mark the line of the **query** that doesn't match the index"), "busca.sql", """
CREATE INDEX ON glossario
USING hnsw (embedding vector_cosine_ops);

SELECT id, texto
FROM glossario
ORDER BY embedding <-> '[0.1, 0.3, 0.2]'
LIMIT 5;
""", ["<->"], L("O índice é de cosseno (`vector_cosine_ops`), e a consulta ordena por `<->`, que é euclidiana. Troque por `<=>`, a distância de cosseno do pgvector. Não daria erro nenhum: viria devagar e, se os vetores não estiverem normalizados, em outra ordem.", "The index is for cosine (`vector_cosine_ops`), and the query sorts by `<->`, which is Euclidean. Change it to `<=>`, pgvector's cosine distance. Nothing would raise an error: it would be slow and, if the vectors aren't normalised, in a different order."),
        [L("No pgvector, `<->` é L2, `<=>` é cosseno e `<#>` é produto interno com o sinal trocado.", "In pgvector, `<->` is L2, `<=>` is cosine and `<#>` is inner product with the sign flipped."), L("O índice diz `cosine`. Qual operador aparece na consulta?", "The index says `cosine`. Which operator does the query use?")],
        porques={"vector_cosine_ops": L("O índice está bem escrito: ele serve buscas por cosseno. Quem destoa é a consulta.", "The index is fine: it serves cosine searches. The odd one out is the query."), "LIMIT 5": L("O `LIMIT` está certo, e o índice até precisa dele para ajudar.", "The `LIMIT` is right; the index even needs it to help.")})],
    escolha(L("Metade da base foi normalizada e metade não. A busca usa produto interno. Quem leva vantagem?", "Half of the base was normalised and half wasn't. The search uses inner product. Who has the advantage?"),
        [(L("Os vetores normalizados, porque são mais precisos", "The normalised vectors, because they're more precise"), False, L("Normalizar não aumenta a precisão. Só tira o comprimento.", "Normalising doesn't add precision. It only removes length.")),
         (L("Os vetores compridos, mesmo que o assunto combine menos", "The long vectors, even when the subject fits less"), True, L("O produto interno cresce com o comprimento. Eles sobem na lista sem merecer.", "The inner product grows with length. They climb the list undeservedly.")),
         (L("Nenhum, porque o produto interno já ignora o comprimento", "Neither, because the inner product already ignores length"), False, L("Quem ignora é o cosseno. O produto interno só ignora se todos medirem 1.", "Cosine is the one that ignores it. The inner product only does if they all measure 1."))],
        L("Meio normalizado é uma armadilha: a lista mistura duas escalas. Normalize na entrada, e a consulta também.", "Half-normalised is a trap: the list mixes two scales. Normalise on the way in, and the query too."),
        [L("Multiplique um vetor por 10 e refaça o produto interno.", "Multiply a vector by 10 and redo the inner product."), L("Produto interno maior quer dizer “mais parecido” para o banco.", "To the database, a larger inner product means “more alike”.")]),
    L("Normalize tudo do mesmo jeito, e confira se a régua da consulta é a mesma do índice.", "Normalise everything the same way, and check that the query's ruler matches the index's."),
    [escolha(L("Com todos os vetores normalizados, o que muda ao trocar cosseno por distância euclidiana?", "With every vector normalised, what changes when you swap cosine for Euclidean distance?"),
        [(L("Os números mudam, a ordem dos vizinhos não", "The numbers change, the neighbours' order doesn't"), True, L("Uma régua é função da outra, então a ordem se mantém.", "One ruler is a function of the other, so the order holds.")),
         (L("A ordem dos vizinhos muda, os números não", "The neighbours' order changes, the numbers don't"), False, L("É o contrário: o valor é outro, a ordem é igual.", "It's the other way round: different value, same order.")),
         (L("Mudam os números e também a ordem dos vizinhos", "Both the numbers and the neighbours' order change"), False, L("Isso acontece quando os vetores têm comprimentos diferentes.", "That happens when the vectors have different lengths."))],
        L("L2 ao quadrado = 2 × distância de cosseno, quando todos medem 1.", "Squared L2 = 2 × cosine distance, when they all measure 1."),
        [L("Se um número cresce sempre que o outro cresce, a ordem muda?", "If one number grows whenever the other does, can the order change?"), L("Lembre da relação: L2² = 2 × distância de cosseno.", "Remember the relation: L2² = 2 × cosine distance.")])], desafio=True))

# ================= 03 Sentido =================
M.append(missao("m03a", L("Quem escreve os números", "Who writes the numbers"), "starling",
    L("Ninguém daqui escolheu os 384 números de cada texto. Quem escolheu foi um **modelo**, que leu uma montanha de frases e aprendeu a pôr as parecidas no mesmo canto do céu. Ele faz isso bem com o que leu. Com o que nunca leu, ele improvisa e não avisa.",
      "Nobody here picked the 384 numbers of each text. A **model** did, after reading a mountain of sentences and learning to put similar ones in the same corner of the sky. It does well with what it has read. With what it hasn't, it improvises and doesn't tell you."),
    L("O vetor que representa um texto se chama **embedding**. Quem faz é um modelo já treinado.\n- O mesmo texto, no mesmo modelo, dá o mesmo vetor.\n- Modelos diferentes desenham céus diferentes. Comparar vetores de dois modelos não faz sentido, mesmo que tenham a mesma quantidade de números.\n- Por isso a base e a consulta usam **o mesmo modelo, na mesma versão**.\nOs textos deste jogo são 624 definições dos glossários da Code Fauna, transformadas pelo modelo aberto all-MiniLM-L6-v2.",
      "The vector that represents a text is called an **embedding**. It's made by a trained model.\n- The same text, in the same model, gives the same vector.\n- Different models draw different skies. Comparing vectors from two models makes no sense, even if they're the same size.\n- So the base and the query use **the same model, in the same version**.\nThe texts in this game are 624 definitions from Code Fauna's glossaries, turned into vectors by the open model all-MiniLM-L6-v2."),
    [termo("Embedding", L("O vetor que um modelo produz para representar um texto, uma imagem ou um som.", "The vector a model produces to represent a text, an image or a sound.")),
     termo(L("Modelo de embeddings", "Embedding model"), L("O programa treinado que transforma o dado em vetor. É escolhido antes do banco, e pesa mais que ele no resultado.", "The trained program that turns data into a vector. You choose it before the database, and it matters more for the result."))],
    [ordenar(L("Ponha em ordem o caminho de um texto até virar resposta", "Put in order a text's path to becoming an answer"),
        [L("Separar os textos em trechos", "Split the texts into chunks"), L("Transformar cada trecho em vetor com um modelo", "Turn each chunk into a vector with a model"), L("Guardar no banco o vetor, o trecho e a origem", "Store the vector, the chunk and its source in the database"), L("Transformar a pergunta em vetor com o mesmo modelo", "Turn the question into a vector with the same model"), L("Buscar os vizinhos e mostrar os trechos", "Search for neighbours and show the chunks")],
        L("As três primeiras etapas acontecem antes, uma vez por texto. As duas últimas acontecem a cada pergunta. O banco vetorial cuida de guardar e buscar; quem dá sentido é o modelo.", "The first three steps happen beforehand, once per text. The last two happen for every question. The vector database handles storing and searching; the model is what gives meaning."),
        [L("O que precisa estar pronto antes da primeira pergunta?", "What has to be ready before the first question?"), L("Trecho, vetor, banco. Depois pergunta e busca.", "Chunk, vector, database. Then question and search.")]),
     escolha(L("A base foi criada com o modelo A, de 384 números. Você troca para o modelo B, também de 384, só nas perguntas novas. O que acontece?", "The base was built with model A, 384 numbers. You switch to model B, also 384, only for new questions. What happens?"),
        [(L("O banco recusa a consulta, porque percebe a troca", "The database rejects the query, because it notices the switch"), False, L("A quantidade é a mesma. Para o banco, são só 384 números.", "The size is the same. To the database, it's just 384 numbers.")),
         (L("A busca melhora, porque o modelo B é mais recente", "The search improves, because model B is newer"), False, L("A posição de um texto no céu do B não tem relação com o céu do A.", "A text's position in B's sky has no relation to A's sky.")),
         (L("A busca responde sem erro, mas os vizinhos viram acaso", "The search answers with no error, but the neighbours are random"), True, L("É a pior falha: silenciosa. Trocar de modelo obriga a refazer todos os vetores.", "It's the worst kind of failure: silent. Changing models means redoing every vector."))],
        L("Guarde junto de cada vetor o nome e a versão do modelo. No dia da troca, é isso que evita misturar os dois.", "Store the model's name and version with each vector. On the day you switch, that's what keeps the two from mixing."),
        [L("O banco sabe qual modelo fez os números?", "Does the database know which model made the numbers?"), L("Dois mapas de cidades diferentes podem ter o mesmo tamanho de papel.", "Maps of two different cities can be on paper of the same size.")])],
    multipla(L("Você vai escolher um modelo de embeddings para uma biblioteca de receitas em português. O que vale conferir antes?", "You're choosing an embedding model for a library of recipes in Portuguese. What should you check first?"),
        [(L("Se ele foi treinado com textos em português", "Whether it was trained on Portuguese text"), True), (L("Quantos números tem o vetor, porque isso é memória", "How many numbers the vector has, because that's memory"), True), (L("Se a licença permite o uso que você quer", "Whether the licence allows your use"), True), (L("Se ele pede um prefixo diferente para pergunta e para texto", "Whether it needs a different prefix for questions and texts"), True), (L("Se o nome dele termina com um número maior", "Whether its name ends in a bigger number"), False), (L("O tamanho máximo de texto que ele lê de uma vez", "The longest text it reads at once"), True)],
        L("Idioma, dimensão, licença, prefixo e tamanho do trecho. E, antes de decidir, um teste com perguntas suas: a nota geral de um modelo não diz como ele vai no seu assunto.", "Language, dimension, licence, prefix and chunk size. And, before deciding, a test with your own questions: a model's overall score doesn't say how it does on your subject."),
        [L("Quatro das cinco mudam o resultado, o custo ou o direito de usar.", "Four of the five change the result, the cost or the right to use it."), L("O número no nome é só marca.", "The number in the name is just branding.")]),
    L("Base e consulta: mesmo modelo, mesma versão. Trocou o modelo, refaça todos os vetores.", "Base and query: same model, same version. Change the model, redo every vector."),
    [escolha(L("Por que guardar o nome do modelo junto com cada vetor?", "Why store the model's name with each vector?"),
        [(L("Para o banco calcular a distância mais depressa", "So the database computes distances faster"), False, L("O nome não entra na conta.", "The name isn't part of the arithmetic.")),
         (L("Para nunca comparar vetores de modelos diferentes", "So you never compare vectors from different models"), True, L("Vetores de modelos diferentes vivem em céus diferentes.", "Vectors from different models live in different skies.")),
         (L("Para o texto original poder ser apagado do banco", "So the original text can be deleted from the database"), False, L("O texto continua necessário para mostrar e para refazer os vetores.", "You still need the text, to show it and to redo the vectors."))],
        L("O erro de misturar modelos não aparece como erro. O nome guardado é a sua defesa.", "Mixing models doesn't show up as an error. The stored name is your defence."),
        [L("O que acontece se dois modelos se misturarem?", "What happens if two models mix?"), L("Nada avisa. Só a sua anotação.", "Nothing warns you. Only your note does.")])]))

M.append(missao("m03b", L("Trecho grande, trecho pequeno", "Big chunk, small chunk"), "garca",
    L("Trouxeram-me um livro inteiro e pediram um vetor só. Pintei, e saiu um cinza: um pouco de cada assunto, nada de nenhum. Depois trouxeram uma palavra por vez. Saiu preto no branco, e sem sentido nenhum. O tamanho do trecho é metade do trabalho.",
      "They brought me a whole book and asked for a single vector. I painted it and got grey: a bit of every subject, nothing of any. Then they brought one word at a time. I got black on white, and no meaning at all. Chunk size is half the job."),
    L("Um vetor resume um trecho. Se o trecho mistura assuntos, o vetor fica no meio deles: meio parecido com tudo, muito parecido com nada.\n- **Grande demais:** o assunto se dilui, e o modelo ainda corta o que passa do limite dele.\n- **Pequeno demais:** falta contexto. “Ele subiu 10%” não diz quem é ele.\n- Uma **sobra** entre trechos vizinhos evita partir uma ideia ao meio.\nNão há tamanho certo para tudo. Corte por parágrafo ou seção quando der, e teste.",
      "One vector sums up one chunk. If the chunk mixes subjects, the vector lands between them: a bit like everything, very like nothing.\n- **Too big:** the subject gets diluted, and the model cuts off whatever goes past its limit.\n- **Too small:** context is missing. “It rose 10%” doesn't say what it is.\n- An **overlap** between neighbouring chunks avoids splitting an idea in half.\nNo size is right for everything. Cut by paragraph or section when you can, and test."),
    [termo(L("Trecho (chunk)", "Chunk"), L("O pedaço de texto que vira um vetor. É também o que a busca devolve.", "The piece of text that becomes one vector. It's also what the search returns.")),
     termo(L("Sobra (overlap)", "Overlap"), L("As palavras repetidas entre o fim de um trecho e o começo do próximo.", "The words repeated between the end of one chunk and the start of the next.")),
     termo("Token", L("Pedaço de palavra que o modelo lê. O limite do modelo é contado em tokens, e uma palavra pode virar dois ou mais. O MiniLM deste jogo lê até 256; o resto é ignorado sem aviso.", "A piece of a word the model reads. A model's limit is counted in tokens, and one word may become two or more. This game's MiniLM reads up to 256; the rest is ignored with no warning."))],
    [python(L("Corte uma lista de palavras em trechos, repetindo `sobra` palavras entre um e outro", "Cut a list of words into chunks, repeating `overlap` words between them"), "trechos.py", """
def cortar(palavras, tamanho, sobra):
    trechos = []
    passo = tamanho
    for inicio in range(0, len(palavras), passo):
        trechos.append(palavras[inicio:inicio + tamanho])
        if inicio + tamanho >= len(palavras):
            break
    return trechos
""", [caso(L("Sem sobra, nada se repete", "With no overlap, nothing repeats"), "def test_zero():\n    assert cortar(list('abcdef'), 3, 0) == [['a', 'b', 'c'], ['d', 'e', 'f']]"),
      caso(L("Com sobra 1, a última palavra volta no trecho seguinte", "With overlap 1, the last word comes back in the next chunk"), "def test_sobra():\n    assert cortar(list('abcde'), 3, 1) == [['a', 'b', 'c'], ['c', 'd', 'e']]", porque=L("Para repetir uma palavra, o próximo trecho precisa começar uma posição antes.", "To repeat one word, the next chunk has to start one position earlier.")),
      caso(L("Nenhuma palavra se perde", "No word is lost"), "def test_todos():\n    palavras = [str(i) for i in range(53)]\n    assert sorted(set(p for t in cortar(palavras, 10, 3) for p in t), key=int) == palavras")],
     """
def cortar(palavras, tamanho, sobra):
    trechos = []
    passo = tamanho - sobra
    for inicio in range(0, len(palavras), passo):
        trechos.append(palavras[inicio:inicio + tamanho])
        if inicio + tamanho >= len(palavras):
            break
    return trechos
""", L("O passo menor que o trecho é o que cria a sobra. Ela custa: com sobra de 30%, a base fica com uns 40% a mais de vetores.", "A step smaller than the chunk is what creates the overlap. It has a cost: with 30% overlap, the base ends up with about 40% more vectors."),
     [L("O trecho seguinte começa em `inicio + passo`. Onde ele deveria começar para repetir palavras?", "The next chunk starts at `inicio + passo`. Where should it start to repeat words?"), L("O passo é o tamanho do trecho menos a sobra.", "The step is the chunk size minus the overlap.")]),
     numero(L("Um manual tem 10.000 palavras. Com trechos de 200 e sobra de 50, o passo é 150. Sem contar o arredondamento da borda, quantos trechos isso dá, mais ou menos?", "A manual has 10,000 words. With chunks of 200 and an overlap of 50, the step is 150. Ignoring rounding at the edge, roughly how many chunks is that?"), 67,
        L("10.000 ÷ 150 dá perto de 67. Sem sobra seriam 50. São 17 vetores a mais para guardar e para medir.", "10,000 ÷ 150 is about 67. With no overlap it would be 50. That's 17 more vectors to store and measure."),
        [L("Cada trecho novo anda um passo.", "Each new chunk moves one step."), L("Divida 10.000 por 150.", "Divide 10,000 by 150.")], tolerancia=1.5, unidade=L("trechos", "chunks"))],
    escolha(L("A busca num manual devolve sempre o mesmo trecho genérico, de quatro páginas, para qualquer pergunta. O que tentar primeiro?", "Searching a manual always returns the same generic four-page chunk, whatever the question. What should you try first?"),
        [(L("Aumentar o k, para o trecho certo aparecer mais abaixo", "Raise k, so the right chunk shows up further down"), False, L("Ele pode até aparecer, mas o genérico continua no topo de tudo.", "It might, but the generic one stays on top of everything.")),
         (L("Trocar o banco vetorial por outro que seja mais rápido", "Swap the vector database for a faster one"), False, L("Outro banco devolveria os mesmos vizinhos, só que antes.", "Another database would return the same neighbours, only sooner.")),
         (L("Cortar em trechos menores, um assunto em cada", "Cut into smaller chunks, one subject each"), True, L("Quatro páginas de assuntos misturados viram um vetor no meio do céu, um pouco parecido com qualquer pergunta.", "Four pages of mixed subjects become a vector in the middle of the sky, a bit like any question."))],
        L("Vetor no meio de tudo aparece em tudo. A causa estava no corte do texto, bem antes do banco.", "A vector in the middle of everything shows up in everything. The cause was how the text was cut, long before the database."),
        [L("Que tipo de vetor fica perto de qualquer pergunta?", "What kind of vector is near any question?"), L("Quatro páginas têm quantos assuntos?", "How many subjects fit in four pages?")]),
    L("Um trecho, um assunto. Corte onde o texto já se divide, deixe uma sobra pequena e teste com perguntas de verdade.", "One chunk, one subject. Cut where the text already divides, leave a small overlap and test with real questions."),
    [escolha(L("Para que serve a sobra entre trechos?", "What is the overlap between chunks for?"),
        [(L("Para o banco gastar menos memória com cada texto", "So the database spends less memory on each text"), False, L("É o contrário: palavras repetidas dão mais vetores.", "The opposite: repeated words mean more vectors.")),
         (L("Para uma ideia na divisa caber inteira em um deles", "So an idea on the boundary fits whole in one of them"), True, L("Sem sobra, metade da frase fica em cada lado.", "Without it, half the sentence lands on each side.")),
         (L("Para todos os trechos terem o mesmo assunto", "So that all chunks share the same subject"), False, L("Ela repete palavras, não uniformiza assuntos.", "It repeats words, it doesn't level subjects."))],
        L("A sobra protege a borda, e custa vetores a mais.", "The overlap protects the edge, and costs extra vectors."),
        [L("O que acontece com uma frase bem na linha do corte?", "What happens to a sentence right on the cut?"), L("Repetir as últimas palavras salva a frase partida.", "Repeating the last words saves the split sentence.")])]))

M.append(missao("m03c", L("O vizinho absurdo", "The absurd neighbour"), "tico",
    L("Fiz a pergunta em português: “quanto cada pão que eu vendo me custa?”. O primeiro da lista foi **Pix**. Depois, **Simples Nacional**. Pix?! O banco está quebrado, vou trocar!",
      "I asked in Portuguese: “quanto cada pão que eu vendo me custa?” (how much does each loaf I sell cost me?). First on the list was **Pix**, a payment system. Then a tax scheme. Pix?! The database is broken, I'm replacing it!"),
    L("Antes de culpar o banco, siga o caminho do texto. Um vizinho absurdo quase sempre nasce em um destes lugares:\n- **Texto:** trecho cortado, misturado, vazio ou cheio de menu e rodapé.\n- **Representação:** o modelo não conhece o idioma, o jargão ou o assunto. Ele também carrega os vieses do que leu.\n- **Medida:** régua errada, ou vetores sem normalizar.\n- **Índice:** um atalho que pulou o vizinho certo. Só este some com a busca exata.",
      "Before blaming the database, follow the text's path. An absurd neighbour nearly always starts in one of these places:\n- **Text:** a chunk that's cut, mixed, empty or full of menus and footers.\n- **Representation:** the model doesn't know the language, the jargon or the subject. It also carries the biases of what it read.\n- **Measure:** the wrong ruler, or vectors left unnormalised.\n- **Index:** a shortcut that skipped the right neighbour. Only this one goes away with exact search."),
    [termo(L("Viés do modelo", "Model bias"), L("Associações que o modelo aprendeu com os textos do treino e repete, inclusive preconceitos.", "Associations the model learned from its training texts and repeats, prejudice included.")),
     termo(L("Diagnóstico por eliminação", "Diagnosis by elimination"), L("Mudar uma coisa por vez (idioma, texto, medida, índice) e ver qual muda o resultado.", "Changing one thing at a time (language, text, measure, index) and seeing which one changes the result."))],
    [escolha(L("A mesma pergunta, no mesmo banco, em dois idiomas. Os vetores dos textos vieram das versões em inglês, e o modelo foi treinado com inglês. Onde está o defeito?", "The same question, on the same database, in two languages. The texts' vectors came from the English versions, and the model was trained on English. Where's the fault?"),
        [(L("Na medida: o cosseno não funciona com perguntas longas", "In the measure: cosine doesn't work for long questions"), False, L("A medida é a mesma nas duas tabelas, e a segunda funcionou.", "The measure is the same in both tables, and the second one worked.")),
         (L("Na representação: o modelo mal conhece o português", "In the representation: the model barely knows Portuguese"), True, L("Só o idioma da pergunta mudou, e o resultado virou outro. Ele se apega a palavras soltas que parecem portuguesas.", "Only the question's language changed, and the result became another. It clings to stray words that look Portuguese.")),
         (L("No índice: o atalho pulou os textos sobre preço de pão", "In the index: the shortcut skipped the texts on bread prices"), False, L("As duas buscas mediram tudo. Não há atalho nenhum aqui.", "Both searches measured everything. There's no shortcut here."))],
        L("O banco fez o que pediram. Para uma base em português, use um modelo treinado com vários idiomas, dos dois lados. E repare que a pergunta boa também não acertou em cheio: **Brinde** veio antes de **Custo por vendido**.", "The database did what it was asked. For a base in Portuguese, use a model trained on several languages, on both sides. And note that even the good question wasn't spot on: **Freebie** came before **Cost per unit sold**."),
        [L("Compare as tabelas: o que mudou de uma para a outra?", "Compare the tables: what changed from one to the other?"), L("Se só o idioma mudou, quem é que lê o idioma?", "If only the language changed, who is it that reads the language?")],
        [achados("Quanto cada pão que eu vendo me custa?", 3, cons="pt", legenda=L("Pergunta em português: “Quanto cada pão que eu vendo me custa?”", "Question in Portuguese: “Quanto cada pão que eu vendo me custa?”")), achados("Quanto cada pão que eu vendo me custa?", 3, legenda=L("A mesma pergunta em inglês", "The same question in English"))]),
     classificar(L("De onde vem cada vizinho absurdo?", "Where does each absurd neighbour come from?"),
        [("texto", L("Texto", "Text")), ("rep", L("Representação", "Representation")), ("medida", L("Medida", "Measure")), ("indice", L("Índice", "Index"))],
        [(L("O trecho guardado era só “Clique aqui para voltar ao menu”", "The stored chunk was just “Click here to go back to the menu”"), "texto"), (L("O modelo não conhece a sigla interna da empresa", "The model doesn't know the company's internal acronym"), "rep"), (L("Produto interno com vetores de comprimentos diferentes", "Inner product with vectors of different lengths"), "medida"), (L("Com a busca exata, o vizinho certo aparece em primeiro", "With exact search, the right neighbour comes first"), "indice"), (L("Para “enfermagem”, só aparecem textos sobre mulheres", "For “nursing”, only texts about women come up"), "rep")],
        L("O último é viés: o modelo repete a associação que leu. Nenhum ajuste de banco conserta isso; é preciso medir por grupo e escolher outro modelo ou outra base.", "The last one is bias: the model repeats the association it read. No database tuning fixes that; you have to measure by group and choose another model or another base."),
        [L("Pergunte: o que eu mudaria para esse vizinho sumir?", "Ask: what would I change to make that neighbour go away?"), L("Se a busca exata resolve, o culpado é o atalho.", "If exact search solves it, the shortcut is to blame.")])],
    escolha(L("Compare as duas tabelas. Nas distâncias, a de baixo parece melhor: 0,34 contra 0,49. Ela usa a base e a pergunta em português. O que essa diferença quer dizer?", "Compare the two tables. By distance, the lower one looks better: 0.34 against 0.49. It uses the base and the question in Portuguese. What does that difference mean?"),
        [(L("Que a base em português é a melhor, por ter distâncias menores", "That the Portuguese base is better, for having smaller distances"), False, L("Leia os textos: Pesos de atenção e Roteamento não falam de pão.", "Read the texts: Attention weights and Routing aren't about bread.")),
         (L("Quase nada: distância só se compara dentro da mesma base", "Almost nothing: distances only compare within the same base"), True, L("Para este modelo, tudo que é português parece com tudo que é português. As distâncias encolhem, e a busca piora.", "To this model, anything Portuguese looks like anything Portuguese. Distances shrink, and the search gets worse.")),
         (L("Que a conta de uma das duas tabelas foi feita com erro", "That one of the two tables was computed wrongly"), False, L("As duas contas estão certas. O que muda é o que os vetores representam.", "Both calculations are right. What changes is what the vectors represent."))],
        L("Para esta pergunta, um corte de 0,5 deixaria passar 109 textos na base em português e só 1 na base em inglês. Corte se calibra para cada modelo e cada base, lendo exemplos.", "For this question, a 0.5 cutoff would let 109 texts through on the Portuguese base and just 1 on the English one. You calibrate the cutoff for each model and base, by reading examples."),
        [L("Leia os textos antes dos números.", "Read the texts before the numbers."), L("Qual das tabelas fala de custo de produto?", "Which table talks about product cost?")],
        [achados("Quanto cada pão que eu vendo me custa?", 3, legenda=L("Base e pergunta em inglês", "Base and question in English")), achados("Quanto cada pão que eu vendo me custa?", 3, cons="pt", base="pt", legenda=L("Base e pergunta em português", "Base and question in Portuguese"))]),
    L("Vizinho absurdo: confira texto, representação, medida e índice, mudando uma coisa por vez.", "Absurd neighbour: check text, representation, measure and index, changing one thing at a time."),
    [escolha(L("Qual teste separa um defeito do índice de um defeito do modelo?", "Which test separates an index fault from a model fault?"),
        [(L("Repetir a consulta medindo todos os textos", "Repeat the query, measuring every text"), True, L("Se o vizinho certo aparece na busca exata, o atalho é que o perdeu.", "If the right neighbour shows up in exact search, the shortcut lost it.")),
         (L("Repetir a consulta em outro horário do dia", "Repeat the query at another time of day"), False, L("Os vetores são os mesmos a qualquer hora.", "The vectors are the same at any hour.")),
         (L("Repetir a consulta pedindo menos resultados", "Repeat the query asking for fewer results"), False, L("Pedir menos só esconde o problema.", "Asking for fewer only hides the problem."))],
        L("A busca exata tira o índice da história. O que sobrar vem do texto, do modelo ou da medida.", "Exact search takes the index out of the story. Whatever's left comes from the text, the model or the measure."),
        [L("Como fazer a busca sem usar atalho nenhum?", "How do you search with no shortcut at all?"), L("Medir tudo é a referência.", "Measuring everything is the reference.")])], desafio=True))
