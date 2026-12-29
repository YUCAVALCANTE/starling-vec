"""Parte 3, Voo: Triângulo, Regiões e Caminhos."""
from conteudo import *
M = []

# ================= 07 Triângulo =================
M.append(missao("m07a", L("Descartar sem medir", "Discarding without measuring"), "garca",
    L("Finco uma vara no chão e anoto, uma vez só, a distância dela até cada ave. Quando chega uma pergunta, meço a distância da pergunta até a vara. E então risco da lista, sem medir, quem não tem como estar perto. Não é palpite: é geometria.",
      "I plant a stick in the ground and write down, just once, its distance to each bird. When a question comes, I measure the distance from the question to the stick. Then I cross off the list, unmeasured, whoever can't possibly be near. It isn't a guess: it's geometry."),
    L("Ir direto nunca é mais longo que passar por um desvio. Essa é a **desigualdade do triângulo**, e dela sai uma economia:\n- a consulta está a **10** da referência;\n- uma ave está a **14** da mesma referência;\n- então a distância entre as duas é de **pelo menos** 14 − 10 = 4.\nEsse valor mínimo é o **piso**. Se você já tem uma vizinha a 2 e só quer as melhores que ela, o piso 4 descarta a ave. Sem medir, e sem risco de errar.",
      "Going straight is never longer than taking a detour. That's the **triangle inequality**, and a saving comes from it:\n- the query is **10** from the reference;\n- a bird is **14** from the same reference;\n- so the distance between them is **at least** 14 − 10 = 4.\nThat minimum is the **floor**. If you already have a neighbour at 2 and only want better ones, the floor of 4 rules the bird out. Unmeasured, and with no risk of being wrong."),
    [termo(L("Referência (pivô)", "Reference (pivot)"), L("Um ponto fixo cuja distância até todos os outros já está anotada.", "A fixed point whose distance to every other point is already written down.")),
     termo(L("Piso", "Floor"), L("A menor distância possível, calculada sem medir. A distância real pode ser maior, nunca menor.", "The smallest possible distance, worked out without measuring. The real one may be larger, never smaller."))],
    [multipla(L("A consulta está a 10 da referência, e a pior vizinha guardada até agora está a 2. Quais aves ainda **precisam** ser medidas?", "The query is 10 from the reference, and the worst neighbour kept so far is at 2. Which birds still **need** measuring?"),
        [("Lua: 3", False), ("Gota: 7,5", False), ("Anil: 9", True), ("Brisa: 10,5", True), ("Cais: 11", True), ("Duna: 14", False), ("Eco: 18", False), ("Foz: 20", False)],
        L("Só passam as que estão entre 8 e 12 da referência: Anil, Brisa e Cais. As outras têm piso maior que 2. De oito medições, sobram três, e o resultado é o mesmo que o de medir tudo.", "Only those between 8 and 12 from the reference pass: Anil, Brisa and Cais. The others have a floor above 2. Out of eight measurements, three remain, and the result is the same as measuring everything."),
        [L("O piso é a diferença entre a distância da ave à referência e 10, sem o sinal.", "The floor is the difference between the bird's distance to the reference and 10, ignoring the sign."), L("Duna: 14 − 10 = 4, maior que 2. Fora. Faça o mesmo com as outras.", "Duna: 14 − 10 = 4, above 2. Out. Do the same with the others.")],
        contexto=nota(L("O número ao lado do nome é a distância da ave até a referência, já anotada.", "The number next to each name is the bird's distance to the reference, already written down."))),
     ceu(L("Agora no papel: a consulta está a **57,7** da referência. Ache as **duas** vizinhas medindo no máximo 5 das 12 aves", "Now on paper: the query is **57.7** from the reference. Find the **two** neighbours, measuring at most 5 of the 12 birds"),
        [(62, 44, "A"), (50, 47, "B"), (41, 57, "C"), (72, 20, "D"), (22, 18, "E"), (16, 44, "F"), (38, 20, "G"), (90, 56, "H"), (84, 14, "I"), (30, 34, "J"), (60, 12, "K"), (94, 30, "L")], (56, 40), 2, [1, 0, 2, 10, 3],
        L("A (a 7,2) e B (a 9,2). Sete aves saíram da conta só pelo caderno. C, D e K tinham piso baixo e precisaram de medida, mesmo estando longe: estão na mesma volta em torno da referência, do outro lado.", "A (at 7.2) and B (at 9.2). Seven birds dropped out from the notebook alone. C, D and K had low floors and needed measuring, even though they're far: they're on the same ring around the reference, on another side."),
        [L("Compare a coluna “até a referência” com 57,7. Diferença grande quer dizer piso grande.", "Compare the “to reference” column with 57.7. A big difference means a big floor."), L("Comece por quem está mais perto de 57,7. Depois de achar uma a 9,2, risque todo mundo com piso maior que isso.", "Start with those closest to 57.7. Once you have one at 9.2, cross off everyone with a higher floor.")],
        modo="pivo", max=5, pivo=(8, 8), porqueFalta=L("Uma ave com piso baixo ficou sem medir. Olhe quem está perto de 57,7 na coluna da referência.", "A bird with a low floor was left unmeasured. Look at who's near 57.7 in the reference column."), porqueDemais=L("Você mediu alguma ave que o piso já descartava.", "You measured a bird the floor had already ruled out."))],
    escolha(L("O piso de uma ave deu 1,4 e a sua pior vizinha está a 9,2. Medindo, a ave está a 22,7. O piso errou?", "A bird's floor came to 1.4 and your worst neighbour is at 9.2. Measured, the bird is at 22.7. Was the floor wrong?"),
        [(L("Sim: ele devia ter dado um valor próximo de 22,7", "Yes: it should have come close to 22.7"), False, L("Ele nunca prometeu o valor exato.", "It never promised the exact value.")),
         (L("Não: ele só promete que a distância não é menor que 1,4", "No: it only promises the distance isn't below 1.4"), True, L("22,7 é maior que 1,4, então a promessa foi cumprida. Só não ajudou a descartar.", "22.7 is above 1.4, so the promise held. It just didn't help discard.")),
         (L("Não: 1,4 e 22,7 são iguais em relação à referência", "No: 1.4 and 22.7 are equal relative to the reference"), False, L("São distâncias diferentes, de coisas diferentes.", "They're different distances, of different things."))],
        L("Piso alto descarta. Piso baixo quer dizer “não sei, meça”. Por isso ele economiza sem nunca perder uma vizinha.", "A high floor discards. A low floor means “I don't know, measure”. That's how it saves work without ever missing a neighbour."),
        [L("Leia a palavra: piso.", "Read the word: floor."), L("O teto pode estar bem mais alto.", "The ceiling can be far higher.")]),
    L("Piso maior que a pior vizinha guardada: descarte sem medo. Piso menor: meça.", "Floor above the worst neighbour kept: discard with no fear. Floor below: measure."),
    [escolha(L("A consulta está a 30 da referência e uma ave está a 22. A menor distância possível entre as duas é…", "The query is 30 from the reference and a bird is 22 from it. The smallest possible distance between them is…"),
        [("52", False, L("Essa é a maior possível: uma de cada lado da referência.", "That's the largest possible: one on each side of the reference.")), ("8", True, L("30 − 22, quando as duas estão do mesmo lado.", "30 − 22, when both are on the same side.")), ("0", False, L("Só daria zero se as duas estivessem à mesma distância da referência.", "It could only be zero if both were the same distance from the reference."))],
        L("O piso é a diferença entre as duas distâncias.", "The floor is the difference between the two distances."),
        [L("Ponha as duas do mesmo lado, em linha.", "Put both on the same side, in a line."), "30 − 22."])]))

M.append(missao("m07b", L("Uma busca que pula", "A search that skips"), "tico",
    L("Descartar sem medir? É comigo mesmo! Escrevi a busca com a vara da Mestra Garça. Está dando a resposta certa, só que… continua medindo todo mundo. Cadê a economia?",
      "Discard without measuring? That's my thing! I wrote the search with Master Heron's stick. It gives the right answer, only… it still measures everyone. Where's the saving?"),
    L("Uma busca com referência tem três momentos:\n1. **Antes**, uma vez: guardar a distância de cada texto até a referência.\n2. **Na pergunta:** medir a consulta até a referência.\n3. **No laço:** calcular o piso de cada texto. Se for maior ou igual à melhor distância já achada, pular.\nO piso é uma subtração. A distância são 384 subtrações, 384 multiplicações, as somas e uma raiz. É daí que vem a economia.",
      "A search with a reference has three moments:\n1. **Beforehand**, once: store each text's distance to the reference.\n2. **At query time:** measure the query to the reference.\n3. **In the loop:** work out each text's floor. If it's greater than or equal to the best distance found so far, skip.\nThe floor is one subtraction. The distance is 384 subtractions, 384 multiplications, the additions and a square root. That's where the saving comes from."),
    [termo(L("Poda", "Pruning"), L("Deixar de examinar candidatos que comprovadamente não servem.", "Leaving out candidates that provably don't qualify.")),
     termo(L("Pré-cálculo", "Precomputation"), L("Conta feita antes e guardada, para não repetir a cada pergunta.", "Work done beforehand and stored, so it isn't repeated for every question."))],
    [python(L("Faça a busca pular quem o piso já descarta. Ela devolve a posição da mais próxima e quantas medidas fez", "Make the search skip whoever the floor rules out. It returns the nearest one's position and how many measurements it made"), "buscar.py", """
import numpy as np

def buscar(consulta, base, referencia, guardadas):
    «# guardadas[i]: distância do texto i até a referência|# stored[i]: distance from text i to the reference»
    ate = np.linalg.norm(consulta - referencia)
    melhor, achado, feitas = float("inf"), None, 0
    for i in range(len(base)):
        piso = abs(guardadas[i] - ate)
        d = np.linalg.norm(base[i] - consulta)
        feitas += 1
        if d < melhor:
            melhor, achado = d, i
    return achado, feitas
""", [caso(L("Acha a mais próxima, igual à busca exata", "Finds the nearest, same as exact search"), "import numpy as np\ndef test_exata():\n    r = np.random.default_rng(4)\n    base = r.uniform(0, 100, size=(500, 2))\n    referencia = np.array([0.0, 0.0])\n    guardadas = np.linalg.norm(base - referencia, axis=1)\n    for q in r.uniform(0, 100, size=(10, 2)):\n        assert buscar(q, base, referencia, guardadas)[0] == int(np.argmin(np.linalg.norm(base - q, axis=1)))"),
      caso(L("Em duas dimensões, mede menos da metade", "In two dimensions, it measures less than half"), "import numpy as np\ndef test_poda():\n    r = np.random.default_rng(4)\n    base = r.uniform(0, 100, size=(500, 2))\n    referencia = np.array([0.0, 0.0])\n    guardadas = np.linalg.norm(base - referencia, axis=1)\n    assert buscar(np.array([40.0, 60.0]), base, referencia, guardadas)[1] < 250", porque=L("O piso já está calculado, mas ninguém usa. O que fazer com ele antes de medir `d`?", "The floor is already computed, but nobody uses it. What should you do with it before measuring `d`?"))],
     """
import numpy as np

def buscar(consulta, base, referencia, guardadas):
    ate = np.linalg.norm(consulta - referencia)
    melhor, achado, feitas = float("inf"), None, 0
    for i in range(len(base)):
        piso = abs(guardadas[i] - ate)
        if piso >= melhor:
            continue
        d = np.linalg.norm(base[i] - consulta)
        feitas += 1
        if d < melhor:
            melhor, achado = d, i
    return achado, feitas
""", L("Duas linhas, e a resposta continua exata. Para melhorar mais: visitar primeiro quem tem o menor piso, porque uma boa vizinha achada cedo descarta mais gente.", "Two lines, and the answer is still exact. To improve further: visit the lowest floors first, because a good neighbour found early rules out more."),
     [L("Quando o piso é maior ou igual a `melhor`, medir não muda nada.", "When the floor is greater than or equal to `best`, measuring changes nothing."), L("Antes de calcular `d`: `if piso >= melhor: continue`.", "Before computing `d`: `if floor_of >= best: continue`.")]),
     escolha(L("Com **várias** referências, cada texto tem um piso por referência. Qual deles usar?", "With **several** references, each text has one floor per reference. Which one do you use?"),
        [(L("O menor, porque é o mais cuidadoso com o erro", "The smallest, because it's the most careful about error"), False, L("Todos são verdadeiros. Usar o menor joga informação fora.", "They're all true. Using the smallest throws information away.")),
         (L("O maior, porque todos valem e ele descarta mais", "The largest, because all hold and it discards most"), True, L("Se a distância é pelo menos 2 e também pelo menos 7, ela é pelo menos 7.", "If the distance is at least 2 and also at least 7, it's at least 7.")),
         (L("A média, porque equilibra as várias referências", "The average, because it balances the references"), False, L("A média ainda vale, mas é mais fraca que o maior.", "The average still holds, but it's weaker than the largest."))],
        L("Cada referência é uma testemunha. Basta uma dizer “longe” para descartar.", "Each reference is a witness. One saying “far” is enough to discard."),
        [L("Se duas pessoas dizem “tem no mínimo 2” e “tem no mínimo 7”, o que você sabe?", "If two people say “at least 2” and “at least 7”, what do you know?"), L("Qual piso risca mais nomes?", "Which floor crosses off more names?")])],
    numero(L("A base tem 1.000 textos e 4 referências. A poda descarta 90% dos textos. Quantas distâncias completas são calculadas na consulta, contando as das referências?", "The base has 1,000 texts and 4 references. Pruning discards 90% of the texts. How many full distances are computed for the query, counting those to the references?"), 104,
        L("100 textos que sobraram, mais 4 até as referências: 104, contra 1.000. O que ficou guardado foram 4 números por texto.", "100 texts left, plus 4 to the references: 104, against 1,000. What had to be stored was 4 numbers per text."),
        [L("Quantos textos sobram sem descarte?", "How many texts are left undiscarded?"), L("Some as distâncias da consulta até cada referência.", "Add the query's distances to each reference.")], tolerancia=.4),
    L("Guarde as distâncias até as referências, calcule o piso e pule quem não pode ganhar. O resultado continua exato.", "Store the distances to the references, work out the floor, and skip whoever can't win. The result stays exact."),
    [escolha(L("Por que calcular o piso compensa, se é uma conta a mais por texto?", "Why is the floor worth computing, if it's one more calculation per text?"),
        [(L("Porque é uma subtração, e evita centenas delas", "Because it's one subtraction that avoids hundreds"), True, L("Desde que ele descarte bastante gente.", "As long as it discards plenty.")),
         (L("Porque depois dele a distância completa nunca é necessária", "Because after it the full distance is never needed"), False, L("Quem não foi descartado ainda precisa ser medido.", "Whoever isn't discarded still has to be measured.")),
         (L("Porque ele deixa a resposta mais precisa que a busca exata", "Because it makes the answer more precise than exact search"), False, L("A resposta é a mesma, com menos trabalho.", "The answer is the same, with less work."))],
        L("Conta barata para evitar conta cara. Se quase ninguém for descartado, não compensa.", "Cheap arithmetic to avoid expensive arithmetic. If almost nobody is discarded, it isn't worth it."),
        [L("Quantas operações tem uma distância de 384 números?", "How many operations are in a 384-number distance?"), L("E o piso?", "And the floor?")])]))

M.append(missao("m07c", L("Quando a vara não ajuda", "When the stick doesn't help"), "starling",
    L("No papel, a vara da Mestra descartou quase todo mundo. Levei a mesma ideia para a névoa e… nada. Todos passaram. A geometria não mudou. Então o que foi?",
      "On paper, the Master's stick ruled out almost everyone. I took the same idea into the fog and… nothing. Everyone got through. Geometry didn't change. So what did?"),
    L("O piso é a diferença entre duas distâncias até a referência. Se todas as distâncias são quase iguais, a diferença é quase **zero**, e nada é descartado.\nOu seja: a poda exata depende da **estrutura** dos dados, a mesma da Parte 2.\nHá uma segunda armadilha: o truque só vale para medidas que respeitam a desigualdade do triângulo. A euclidiana e a Manhattan respeitam. A **distância de cosseno**, não.",
      "The floor is the difference between two distances to the reference. If all distances are nearly equal, the difference is nearly **zero**, and nothing gets discarded.\nSo: exact pruning depends on the data's **structure**, the same one from Part 2.\nThere's a second trap: the trick only holds for measures that obey the triangle inequality. Euclidean and Manhattan do. **Cosine distance** doesn't."),
    [termo(L("Métrica", "Metric"), L("Medida de distância que respeita algumas regras, entre elas a desigualdade do triângulo.", "A distance measure that obeys certain rules, the triangle inequality among them.")),
     termo(L("Busca aproximada", "Approximate search"), L("Busca que aceita perder algumas vizinhas em troca de bem menos trabalho.", "Search that accepts missing a few neighbours in exchange for far less work."))],
    [bancada(L("Rode a mesma poda exata em três bandos de 384 colunas. Quanto dá para descartar sem medir?", "Run the same exact pruning on three flocks of 384 columns. How much can be discarded unmeasured?"), "pivos",
        [param("base", L("O bando", "The flock"), [op("folha", "Folha de 2 dimensões", "2-dimensional sheet"), op("textos", "Textos do glossário", "Glossary texts"), op("nevoa", "Ao acaso", "Random")]), param("refs", L("Referências", "References"), [op(1, "1"), op(8, "8"), op(32, "32")], ini=8)], ["descarte", "acerto"],
        [{"base": "folha", "refs": 8}, {"base": "textos", "refs": 8}, {"base": "textos", "refs": 32}, {"base": "nevoa", "refs": 32}],
        L("Na folha, 99% descartadas. Ao acaso, menos de 2%. E nos textos de verdade? Só 1% com 8 referências e 5% com 32. O acerto é 100% em todas: a poda exata nunca erra, ela só pode não ajudar.", "On the sheet, 99% discarded. At random, less than 2%. And on real texts? Just 1% with 8 references and 5% with 32. Recall is 100% throughout: exact pruning is never wrong, it may just not help."),
        [L("Rode os três bandos com a mesma quantidade de referências.", "Run the three flocks with the same number of references."), L("Depois insista nos textos com 32 referências.", "Then push the texts to 32 references.")],
        cobrir={"base": ["folha", "textos", "nevoa"], "refs": [32]}, cobrirTx=L("Rodar os três bandos, e pelo menos um com 32 referências", "Run all three flocks, at least one with 32 references"),
        prever=prever(L("nos textos do glossário, a poda exata vai descartar…", "on the glossary texts, exact pruning will discard…"), [L("quase tudo, como na folha", "almost everything, as on the sheet"), L("mais ou menos metade", "about half"), L("muito pouco", "very little")], 2, L("Os textos têm estrutura, mas uma dimensão intrínseca acima de dez já basta para os pisos ficarem baixos demais."
, "Texts have structure, but an intrinsic dimension above ten is already enough to make the floors too low."))),
     escolha(L("Três vetores de tamanho 1 apontam para 0°, 60° e 120°. A distância de cosseno entre vizinhos é 0,5, e entre as pontas é 1,5. O que isso mostra?", "Three vectors of length 1 point at 0°, 60° and 120°. The cosine distance between neighbours is 0.5, and between the ends it's 1.5. What does this show?"),
        [(L("Que o desvio pelo meio sai mais curto que ir direto", "That the detour is shorter than going straight"), True, L("0,5 + 0,5 = 1, menor que 1,5. A desigualdade do triângulo quebrou, e o piso deixa de valer.", "0.5 + 0.5 = 1, less than 1.5. The triangle inequality broke, and the floor no longer holds.")),
         (L("Que a conta foi feita errada, porque daria 1 no total", "That the sum is wrong, because it should total 1"), False, L("A conta está certa: 1 − cos(120°) = 1,5.", "The sum is right: 1 − cos(120°) = 1.5.")),
         (L("Que vetores de tamanho 1 não podem usar cosseno", "That vectors of length 1 can't use cosine"), False, L("Podem, e a ordem dos vizinhos sai certa. O que não vale é a poda.", "They can, and the neighbours' order is right. What doesn't hold is the pruning."))],
        L("Na nossa folha, usar o piso com distância de cosseno derrubou o acerto para 71%, sem aviso nenhum. A saída: normalizar os vetores e podar com a euclidiana, que dá a mesma ordem.", "On our sheet, using the floor with cosine distance dropped recall to 71%, with no warning at all. The way out: normalise the vectors and prune with Euclidean, which gives the same order."),
        [L("Some as duas pernas do caminho e compare com a linha direta.", "Add the two legs of the path and compare with the straight line."), "0,5 + 0,5 < 1,5"])],
    escolha(L("A poda exata só poupou 5% nos textos, e a base vai crescer para 5 milhões. Qual é o próximo passo razoável?", "Exact pruning saved only 5% on the texts, and the base will grow to 5 million. What's a sensible next step?"),
        [(L("Usar 5 mil referências, até a poda descartar quase tudo", "Use 5 thousand references, until pruning discards almost everything"), False, L("Cada referência custa memória e uma medida por consulta. E o ganho já vinha pequeno.", "Each reference costs memory and a measurement per query. And the gain was already small.")),
         (L("Aceitar perder algumas vizinhas e medir quantas se perdem", "Accept missing some neighbours and measure how many are missed"), True, L("É a troca dos índices aproximados, assunto dos próximos dois mundos.", "That's the trade approximate indexes make, the subject of the next two worlds.")),
         (L("Desistir da busca vetorial, porque os textos são névoa", "Give up on vector search, because texts are fog"), False, L("As buscas funcionaram. O que não funcionou foi poupar trabalho **com garantia**.", "The searches worked. What didn't work was saving work **with a guarantee**."))],
        L("Garantia total custa caro em muitas dimensões. Os bancos vetoriais trocam a garantia por velocidade, e por isso o acerto precisa ser **medido**.", "A full guarantee is costly in many dimensions. Vector databases trade the guarantee for speed, which is why recall has to be **measured**."),
        [L("O que se pode ceder: memória, tempo ou garantia?", "What can you give up: memory, time or the guarantee?"), L("A busca exata ainda serve para conferir uma amostra.", "Exact search is still useful for checking a sample.")]),
    L("A poda exata nunca erra, mas só poupa quando há estrutura forte e a medida respeita o triângulo.", "Exact pruning is never wrong, but it only saves work when structure is strong and the measure obeys the triangle."),
    [escolha(L("Por que a poda por referência falha em dados ao acaso com muitas dimensões?", "Why does reference pruning fail on random data with many dimensions?"),
        [(L("Porque o piso passa da distância verdadeira", "Because the floor goes above the true distance"), False, L("Ele nunca passa. Fica baixo demais.", "It never does. It stays too low.")),
         (L("Porque as distâncias se igualam e o piso some", "Because distances are alike and the floor vanishes"), True, L("Diferença entre números quase iguais é quase nada.", "The difference between near-equal numbers is near nothing.")),
         (L("Porque a referência se perde no meio de tantos pontos", "Because the reference gets lost among so many points"), False, L("Ela continua no mesmo lugar.", "It stays right where it is."))],
        L("Sem contraste entre as distâncias, não há o que descartar.", "With no contrast between distances, there's nothing to discard."),
        [L("Piso é diferença de duas distâncias.", "The floor is a difference of two distances."), L("Na névoa, como são as distâncias?", "In the fog, what are distances like?")])], desafio=True))

# ================= 08 Regiões =================
M.append(missao("m08a", L("A vizinha do outro lado da linha", "The neighbour across the line"), "starling",
    L("O nosso papel foi dividido em quatro partes. A pergunta caiu na de cima, à esquerda, e eu procurei só ali. Achei duas aves e voltei contente. Mas havia uma pertinho, do outro lado da linha. Eu passei por ela!",
      "Our paper was split into four parts. The question landed in the top left, and I looked only there. I found two birds and came back happy. But there was one very close, just across the line. I flew right past her!"),
    L("O índice **IVF** divide a base em regiões:\n- **Antes:** escolhe centros e põe cada texto na região do centro mais próximo.\n- **Na busca:** compara a consulta com os centros, abre só as regiões mais próximas e mede quem está dentro.\nSe a consulta cai perto de uma divisa, a vizinha pode estar do outro lado. Abrir mais regiões acha mais vizinhas e custa mais medidas. Quem decide quantas é você.",
      "The **IVF** index splits the base into regions:\n- **Beforehand:** it picks centres and puts each text in the region of its nearest centre.\n- **When searching:** it compares the query with the centres, opens only the nearest regions and measures whoever is inside.\nIf the query falls near a border, a neighbour may be on the other side. Opening more regions finds more neighbours and costs more measurements. You decide how many."),
    [termo("IVF", L("Índice por regiões. O nome vem de “arquivo invertido”: para cada centro, a lista dos textos dele.", "An index by regions. The name comes from “inverted file”: for each centre, the list of its texts.")),
     termo(L("Visitas (probes)", "Visits (probes)"), L("Quantas regiões a busca abre.", "How many regions the search opens."))],
    [ceu(L("Abra regiões até medir as **duas** vizinhas verdadeiras, com no máximo 8 traços", "Open regions until you've measured the **two** true neighbours, in at most 8 strokes"),
        [(38, 42, "A"), (24, 58, "B"), (18, 46, "C"), (34, 60, "D"), (54, 41, "E"), (74, 58, "F"), (84, 46, "G"), (66, 52, "H"), (40, 27, "I"), (20, 22, "J"), (14, 10, "K"), (30, 10, "L"), (70, 24, "M"), (86, 20, "N"), (78, 8, "O"), (62, 14, "P")], (46, 44), 2, [0, 1],
        L("A está na região da consulta. E está logo depois da linha, na região ao lado. Com uma região só, a segunda colocada seria D, bem mais longe. Foram 8 traços em vez de 16.", "A is in the query's region. E is just past the line, in the region next door. With a single region, second place would go to D, much farther. That took 8 strokes instead of 16."),
        [L("Comece pela região em que a consulta está.", "Start with the region the query is in."), L("De qual divisa a consulta está mais perto? Abra a região do outro lado dela.", "Which border is the query closest to? Open the region beyond it.")],
        modo="regioes", max=8, regioes=[{"t": L("Em cima, à esquerda", "Top left"), "ids": [0, 1, 2, 3]}, {"t": L("Em cima, à direita", "Top right"), "ids": [4, 5, 6, 7]}, {"t": L("Embaixo, à esquerda", "Bottom left"), "ids": [8, 9, 10, 11]}, {"t": L("Embaixo, à direita", "Bottom right"), "ids": [12, 13, 14, 15]}],
        cercas=[[[50, 0], [50, 70]], [[0, 35], [100, 35]]], porqueFalta=L("Tem uma vizinha logo depois de uma divisa. Qual linha está mais perto da consulta?", "There's a neighbour just past a border. Which line is closest to the query?"), porqueDemais=L("Você abriu uma região que não tinha vizinha nenhuma.", "You opened a region with no neighbours in it.")),
     numero(L("Uma base de 1 milhão de textos tem 1.000 regiões do mesmo tamanho. A busca compara a consulta com todos os centros e abre 10 regiões. Quantas distâncias são calculadas?", "A base of 1 million texts has 1,000 regions of equal size. The search compares the query with every centre and opens 10 regions. How many distances are computed?"), 11000,
        L("1.000 centros + 10 regiões × 1.000 textos = 11.000. É 1,1% da base. Na prática as regiões têm tamanhos diferentes, e umas custam mais que outras.", "1,000 centres + 10 regions × 1,000 texts = 11,000. That's 1.1% of the base. In practice regions vary in size, and some cost more than others."),
        [L("Primeiro os centros, depois os textos de dentro.", "First the centres, then the texts inside."), L("Cada região tem 1 milhão ÷ 1.000 textos.", "Each region has 1 million ÷ 1,000 texts.")], tolerancia=1)],
    escolha(L("Uma base tem 1.000 regiões. O que acontece se a busca abrir as 1.000?", "A base has 1,000 regions. What happens if the search opens all 1,000?"),
        [(L("Acha todas as vizinhas, e trabalha mais que a busca exata", "It finds every neighbour, and does more work than exact search"), True, L("Mede a base inteira e ainda os 1.000 centros.", "It measures the whole base plus the 1,000 centres.")),
         (L("Acha todas as vizinhas, com o mesmo trabalho de abrir uma", "It finds every neighbour, for the same work as opening one"), False, L("Cada região aberta custa medir quem está dentro.", "Each region opened costs measuring whoever's inside.")),
         (L("Perde algumas vizinhas, porque o índice é aproximado", "It misses some neighbours, because the index is approximate"), False, L("Com tudo aberto, não sobra onde se esconder.", "With everything open, there's nowhere left to hide."))],
        L("De 1 região a todas, você escolhe um ponto entre rápido e completo. O índice não faz mágica: ele dá um botão.", "From 1 region to all of them, you pick a point between fast and complete. The index does no magic: it gives you a dial."),
        [L("O que cada região aberta acrescenta à conta?", "What does each opened region add to the count?"), L("Não esqueça dos centros.", "Don't forget the centres.")]),
    L("O IVF mede só as regiões mais próximas. A vizinha perdida costuma estar logo depois da divisa.", "IVF measures only the nearest regions. The missed neighbour is usually just past the border."),
    [escolha(L("Um índice por regiões perdeu uma vizinha. Onde ela provavelmente estava?", "A region index missed a neighbour. Where was it, most likely?"),
        [(L("Numa região vizinha, fechada", "In a closed region next door"), True, L("A consulta estava perto da divisa.", "The query was near the border.")),
         (L("Na mesma região, só que mal medida", "In the same region, only badly measured"), False, L("Dentro da região aberta, tudo é medido.", "Inside an open region, everything is measured.")),
         (L("Fora da base, porque foi apagada", "Outside the base, because it was deleted"), False, L("Apagada, ela não seria vizinha.", "If deleted, it wouldn't be a neighbour."))],
        L("O que o IVF não abre, ele não vê.", "What IVF doesn't open, it doesn't see."),
        [L("O que o índice mede, e o que ele pula?", "What does the index measure, and what does it skip?"), L("Pense na ave E.", "Think of bird E.")])]))

M.append(missao("m08b", L("Abrir as gavetas certas", "Opening the right drawers"), "garca",
    L("Um arquivo de gavetas. Em cada gaveta, uma etiqueta: o texto típico que mora ali. Chega a pergunta, leio as etiquetas, abro duas gavetas e deixo as outras fechadas. Quem escreve o código sabe onde o atalho corta.",
      "A cabinet of drawers. On each drawer a label: the typical text that lives there. The question arrives, I read the labels, open two drawers and leave the rest shut. Whoever writes the code knows where the shortcut cuts."),
    L("As “etiquetas” são os **centros**, calculados com um método de agrupamento chamado k-means:\n1. comece com alguns textos como centros;\n2. ponha cada texto no centro mais próximo;\n3. mude cada centro para a média dos textos dele;\n4. repita até quase nada mudar.\nNo pgvector, o índice se chama `ivfflat`, `lists` é a quantidade de regiões, e `probes` é quantas abrir. O valor de fábrica de `probes` é 1, uma região só, e quase sempre é preciso subir. Crie o índice **depois** de carregar os dados: os centros saem deles.",
      "The “labels” are the **centres**, computed with a clustering method called k-means:\n1. start with a few texts as centres;\n2. put each text with its nearest centre;\n3. move each centre to the average of its texts;\n4. repeat until almost nothing changes.\nIn pgvector the index is called `ivfflat`, `lists` is the number of regions, and `probes` is how many to open. The default for `probes` is 1, a single region, and you nearly always need to raise it. Create the index **after** loading the data: the centres come from it."),
    [termo("k-means", L("Método que divide pontos em k grupos, ajustando os centros aos poucos.", "A method that splits points into k groups, adjusting the centres step by step.")),
     termo(L("Centro (centroide)", "Centre (centroid)"), L("A média dos vetores de uma região.", "The average of a region's vectors."))],
    [python(L("Complete a busca por regiões: escolha as `visitas` regiões mais próximas e meça só quem mora nelas", "Complete the region search: pick the `visits` nearest regions and measure only whoever lives in them"), "regioes.py", """
import numpy as np

def buscar(consulta, base, centros, donos, visitas, k):
    «# donos[i]: número da região do texto i|# owners[i]: the region number of text i»
    perto = np.argsort(np.linalg.norm(centros - consulta, axis=1))
    candidatos = np.arange(len(base))
    distancias = np.linalg.norm(base[candidatos] - consulta, axis=1)
    ordem = np.argsort(distancias)[:k]
    return candidatos[ordem], len(candidatos)
""", [caso(L("Uma visita mede só a região mais próxima", "One visit measures only the nearest region"), "import numpy as np\ndef test_uma():\n    base = np.array([[0.0], [1.0], [4.0], [6.0], [9.0], [10.0]])\n    ids, n = buscar(np.array([4.9]), base, np.array([[2.0], [8.0]]), np.array([0, 0, 0, 1, 1, 1]), 1, 1)\n    assert n == 3 and ids.tolist() == [2]", porque=L("`perto` já traz as regiões em ordem. Fique só com os textos cujo dono está nas primeiras.", "`near` already lists the regions in order. Keep only the texts whose owner is among the first.")),
      caso(L("Duas visitas medem as duas", "Two visits measure both"), "import numpy as np\ndef test_duas():\n    base = np.array([[0.0], [1.0], [4.0], [6.0], [9.0], [10.0]])\n    ids, n = buscar(np.array([4.9]), base, np.array([[2.0], [8.0]]), np.array([0, 0, 0, 1, 1, 1]), 2, 2)\n    assert n == 6 and ids.tolist() == [2, 3]"),
      caso(L("Devolve posições da base, não da gaveta", "Returns positions in the base, not in the drawer"), "import numpy as np\ndef test_ids():\n    base = np.array([[0.0], [1.0], [4.0], [6.0], [9.0], [10.0]])\n    ids, n = buscar(np.array([9.8]), base, np.array([[2.0], [8.0]]), np.array([0, 0, 0, 1, 1, 1]), 1, 2)\n    assert ids.tolist() == [5, 4]")],
     """
import numpy as np

def buscar(consulta, base, centros, donos, visitas, k):
    perto = np.argsort(np.linalg.norm(centros - consulta, axis=1))
    candidatos = np.where(np.isin(donos, perto[:visitas]))[0]
    distancias = np.linalg.norm(base[candidatos] - consulta, axis=1)
    ordem = np.argsort(distancias)[:k]
    return candidatos[ordem], len(candidatos)
""", L("Uma linha transformou a busca exata em aproximada. Todo o resto é igual: dentro das gavetas abertas, tudo é medido.", "One line turned exact search into approximate search. Everything else is the same: inside the open drawers, everything gets measured."),
     [L("`np.isin(donos, perto[:visitas])` diz, para cada texto, se a região dele foi escolhida.", "`np.isin(owners, near[:visits])` tells, for each text, whether its region was chosen."), L("Troque a linha de `candidatos` por `np.where(np.isin(donos, perto[:visitas]))[0]`.", "Change the `candidates` line to `np.where(np.isin(owners, near[:visits]))[0]`.")]),
     escolha(L("Alguém criou este índice com a tabela ainda **vazia** e carregou 1 milhão de textos depois. O acerto ficou péssimo. Por quê?", "Someone created this index while the table was still **empty** and loaded 1 million texts afterwards. Recall was terrible. Why?"),
        [(L("Porque `lists = 1000` é um valor proibido para 1 milhão", "Because `lists = 1000` isn't allowed for 1 million"), False, L("É até um bom ponto de partida para esse tamanho.", "It's actually a good starting point for that size.")),
         (L("Porque `probes` só pode ser mudado antes do índice", "Because `probes` can only be changed before the index"), False, L("Ele se ajusta a cada consulta, quando você quiser.", "You can set it per query, whenever you like.")),
         (L("Porque os centros foram escolhidos sem ver os textos", "Because the centres were chosen without seeing the texts"), True, L("As gavetas não têm nada a ver com o que entrou nelas. Recrie o índice com os dados dentro.", "The drawers have nothing to do with what went into them. Rebuild the index with the data in place."))],
        L("O k-means aprende com os dados que encontra. O mesmo problema volta devagar quando a base muda: é o mundo 11.", "k-means learns from the data it finds. The same problem comes back slowly as the base changes: that's world 11."),
        [L("De onde saem os centros?", "Where do the centres come from?"), L("O que há numa tabela vazia para tirar a média?", "What is there to average in an empty table?")],
        codigo("indice.sql", """
CREATE INDEX ON glossario
USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 1000);

SET ivfflat.probes = 10;
"""))],
    escolha(L("Em duas buscas com 10 visitas, uma mediu 4 mil textos e a outra 60 mil. O que explica isso?", "Two searches with 10 visits each: one measured 4 thousand texts, the other 60 thousand. What explains it?"),
        [(L("A segunda consulta tinha um vetor com mais números", "The second query had a vector with more numbers"), False, L("Todas têm a mesma dimensão.", "They all have the same dimension.")),
         (L("As regiões têm tamanhos bem diferentes", "The regions are very different in size"), True, L("O k-means não promete regiões iguais. Assunto muito comum vira gaveta cheia.", "k-means doesn't promise equal regions. A very common subject becomes a full drawer.")),
         (L("A segunda busca pediu mais resultados que a primeira", "The second search asked for more results"), False, L("O k só corta a lista no fim. Não muda quem é medido.", "k only trims the list at the end. It doesn't change who gets measured."))],
        L("A média de trabalho esconde as buscas lentas. Olhe também as piores: é nelas que a pessoa espera.", "Average work hides the slow searches. Look at the worst ones too: that's where someone is waiting."),
        [L("O que se mede dentro de uma região aberta?", "What gets measured inside an open region?"), L("Todas as gavetas têm a mesma quantidade de textos?", "Do all drawers hold the same number of texts?")]),
    L("Centros saem dos dados: carregue antes, crie o índice depois, e lembre que as regiões têm tamanhos diferentes.", "Centres come from the data: load first, create the index after, and remember regions vary in size."),
    [escolha(L("No `ivfflat`, o que `probes` controla?", "In `ivfflat`, what does `probes` control?"),
        [(L("Quantas regiões existem no índice", "How many regions the index has"), False, L("Isso é `lists`.", "That's `lists`.")),
         (L("Quantos resultados a busca devolve", "How many results the search returns"), False, L("Isso é o `LIMIT`.", "That's `LIMIT`.")),
         (L("Quantas regiões a busca abre", "How many regions the search opens"), True, L("Mais regiões, mais acerto, mais trabalho.", "More regions, more recall, more work."))],
        L("`lists` se decide na criação; `probes`, na consulta.", "`lists` is set at creation; `probes`, at query time."),
        [L("To probe, em inglês, é sondar, examinar.", "To probe is to examine."), L("O que a busca examina?", "What does the search examine?")])]))

M.append(missao("m08c", L("O preço de cada vizinha", "The price of each neighbour"), "tico",
    L("Uma região só: rapidíssimo! E eu acertei 60%. A Mestra não achou graça. Abri todas: 100%, e fui o último a chegar. Deve existir um meio-termo, e eu vou achar no **olho**! …Ou medindo, tá bom.",
      "A single region: super fast! And I got 60%. The Master wasn't amused. I opened them all: 100%, and I came in last. There must be a middle ground, and I'll find it by **eye**! …Or by measuring, fine."),
    L("Não existe “a melhor configuração”. Existe uma curva: mais trabalho, mais acerto.\n- **Acerto (recall):** das 10 vizinhas verdadeiras, quantas o índice achou.\n- **Trabalho:** que parte da base foi medida.\nO jeito certo de escolher: separar perguntas de verdade, rodar a **busca exata** uma vez para saber a resposta, testar várias configurações e ficar com a mais barata que cumpre o acerto combinado.",
      "There's no “best setting”. There's a curve: more work, more recall.\n- **Recall:** of the 10 true neighbours, how many the index found.\n- **Work:** what share of the base was measured.\nThe right way to choose: set aside real questions, run **exact search** once to know the answers, test several settings and keep the cheapest one that meets the agreed recall."),
    [termo(L("Curva de acerto por trabalho", "Recall–work curve"), L("O desenho que mostra o que cada configuração custa e o que ela entrega.", "The chart showing what each setting costs and what it delivers.")),
     termo(L("Resposta de referência", "Ground truth"), L("O resultado da busca exata, usado para corrigir a prova do índice.", "Exact search's result, used to mark the index's exam."))],
    [bancada(L("Ache uma configuração com pelo menos 85% de acerto medindo no máximo um terço dos textos", "Find a setting with at least 85% recall that measures at most a third of the texts"), "regioes",
        [param("grupos", L("Regiões no índice", "Regions in the index"), [op(x, str(x)) for x in (8, 16, 32, 64)], ini=16), param("visitas", L("Regiões abertas", "Regions opened"), [op(x, str(x)) for x in (1, 2, 4, 8, 16)])], ["acerto", "trabalho"],
        [{"grupos": 16, "visitas": 1}, {"grupos": 16, "visitas": 16}, {"grupos": 16, "visitas": 4}],
        L("Com 16 regiões e 4 abertas: 86% de acerto medindo 28%. Com 32 e 8, quase igual: 87% e 31%. Abrindo todas as 16, 100% de acerto, e mais trabalho que a busca exata, por causa dos centros.", "With 16 regions and 4 opened: 86% recall, measuring 28%. With 32 and 8, almost the same: 87% and 31%. Opening all 16 gives 100% recall and more work than exact search, because of the centres."),
        [L("Comece com 16 regiões e vá abrindo mais. Veja como o ponto anda no desenho.", "Start with 16 regions and open more. Watch the dot move on the chart."), L("Abrir perto de um quarto das regiões chega lá.", "Opening about a quarter of the regions gets you there.")],
        metas=[meta(L("Acerto de 85% ou mais", "Recall of 85% or more"), "acerto", ">=", .85, L("Faltam vizinhas: abra mais regiões.", "Neighbours are missing: open more regions.")), meta(L("No máximo um terço da base medida", "At most a third of the base measured"), "trabalho", "<=", 1 / 3, L("Trabalho demais: abra menos regiões, ou divida em mais.", "Too much work: open fewer regions, or split into more."))], graf="curva",
        prever=prever(L("abrir uma região só, a da consulta, acerta quantas das 10 vizinhas?", "opening just one region, the query's, finds how many of the 10 neighbours?"), [L("quase todas", "almost all"), L("um pouco mais da metade", "a bit more than half"), L("quase nenhuma", "almost none")], 1, L("Com 16 regiões e uma aberta, dá 60%. As vizinhas de um texto se espalham por várias regiões.", "With 16 regions and one opened, it's 60%. A text's neighbours are spread over several regions."))),
     escolha(L("O Tico escolheu a configuração com 30 perguntas e publicou “86% de acerto” medidos **nas mesmas 30**. Qual é o problema?", "Tico chose the setting using 30 questions and published “86% recall” measured **on those same 30**. What's the problem?"),
        [(L("Nenhum: são perguntas de verdade, então vale para todas", "None: they're real questions, so it holds for all"), False, L("São de verdade, mas a configuração foi escolhida para agradar a elas.", "They're real, but the setting was picked to please them.")),
         (L("O número pode estar otimista: faltam perguntas novas", "The figure may be optimistic: it needs fresh questions"), True, L("Escolha com umas, meça com outras.", "Choose with some, measure with others.")),
         (L("Faltou medir a velocidade com um cronômetro melhor", "It needed a better stopwatch to measure speed"), False, L("O problema está no acerto, não no tempo.", "The problem is recall, not time."))],
        L("E 30 é pouco: uma pergunta a mais ou a menos muda o resultado. Os números desta bancada têm o mesmo limite, e servem para comparar, não para prometer.", "And 30 is few: one question more or less changes the result. This bench's figures share that limit, and are for comparing, not promising."),
        [L("Quem estuda pela prova acerta a prova.", "Study from the exam and you'll pass the exam."), L("Guarde perguntas que não participaram da escolha.", "Keep questions that played no part in the choice.")])],
    escolha(L("Uma loja usa busca vetorial para sugerir produtos parecidos. Outra equipe usa para achar laudos médicos anteriores de um paciente. As duas pedem “uma configuração boa”. O que você faz?", "A shop uses vector search to suggest similar products. Another team uses it to find a patient's earlier medical reports. Both ask for “a good setting”. What do you do?"),
        [(L("Dou a mesma às duas, já que o banco é o mesmo", "Give both the same, since the database is the same"), False, L("Perder um laudo e perder uma sugestão de camiseta custam coisas bem diferentes.", "Missing a report and missing a T-shirt suggestion cost very different things.")),
         (L("Pergunto quanto custa perder uma vizinha em cada caso", "Ask how much missing a neighbour costs in each case"), True, L("Laudo pede acerto altíssimo, talvez até busca exata com filtro por paciente. Sugestão pode ser mais rápida.", "Reports call for very high recall, maybe even exact search filtered by patient. Suggestions can be faster.")),
         (L("Uso a mais rápida nas duas e aumento se alguém reclamar", "Use the fastest for both and raise it if someone complains"), False, L("Quem perde um laudo não sabe que ele existia. Ninguém vai reclamar.", "Whoever misses a report doesn't know it existed. Nobody will complain."))],
        L("O acerto necessário vem do uso, não do banco. Combine o número antes de ajustar.", "The recall you need comes from the use, not the database. Agree on the number before tuning."),
        [L("O que acontece quando a vizinha perdida era importante?", "What happens when the missed neighbour mattered?"), L("Quem percebe o erro em cada caso?", "Who notices the mistake in each case?")]),
    L("Combine o acerto que o uso exige, meça contra a busca exata e fique com a configuração mais barata que cumpre.", "Agree on the recall the use needs, measure against exact search, and keep the cheapest setting that meets it."),
    [escolha(L("Como saber o acerto de um índice aproximado?", "How do you find out an approximate index's recall?"),
        [(L("Comparando com a busca exata numa amostra de perguntas", "By comparing with exact search on a sample of questions"), True, L("A exata dá o gabarito.", "Exact search is the answer key.")),
         (L("Lendo o valor que o banco informa depois de cada busca", "By reading the value the database reports after each search"), False, L("O índice não sabe o que perdeu.", "The index doesn't know what it missed.")),
         (L("Contando quantos resultados voltaram em cada busca", "By counting how many results each search returned"), False, L("Sempre voltam k, certos ou não.", "k always come back, right or not."))],
        L("O índice erra em silêncio. Quem descobre é o gabarito.", "The index fails silently. The answer key is what reveals it."),
        [L("Quem conhece todas as vizinhas verdadeiras?", "Who knows all the true neighbours?"), L("Quem mede tudo.", "Whoever measures everything.")])], desafio=True))

# ================= 09 Caminhos =================
M.append(missao("m09a", L("De vizinha em vizinha", "From neighbour to neighbour"), "starling",
    L("É assim que a gente voa: cada um só olha as aves em volta. Para achar alguém, pergunto à vizinha mais próxima do destino, que pergunta à dela, e assim por diante. Chego rápido! Só que às vezes caio num **beco**: ninguém em volta está mais perto, e mesmo assim não é o lugar certo.",
      "This is how we fly: each of us only watches the birds around. To find someone, I ask the neighbour closest to the target, who asks hers, and so on. I get there fast! But sometimes I hit a **dead end**: nobody around is closer, and yet it isn't the right place."),
    L("Um índice em **grafo** liga cada texto a alguns vizinhos. A busca anda por essas ligações:\n- comece num texto qualquer;\n- meça os vizinhos dele e vá para o mais próximo da consulta;\n- pare quando ninguém em volta melhorar.\nO **beco** (mínimo local) é o defeito dessa ideia. O remédio é não esquecer os outros candidatos: guardar uma lista e voltar a eles quando o caminho acabar.",
      "A **graph** index links each text to a few neighbours. The search walks along those links:\n- start at any text;\n- measure its neighbours and go to the one nearest the query;\n- stop when nobody around is better.\nThe **dead end** (local minimum) is this idea's flaw. The cure is not to forget the other candidates: keep a list and go back to them when the path runs out."),
    [termo(L("Grafo", "Graph"), L("Pontos ligados por linhas. Aqui, textos ligados aos seus vizinhos.", "Points joined by lines. Here, texts linked to their neighbours.")),
     termo(L("Mínimo local", "Local minimum"), L("Um lugar melhor que todos os vizinhos dele, mas não o melhor de todos.", "A place better than all its neighbours, but not the best of all."))],
    [ceu(L("Você está em **A** e só pode voar pelas ligações. Chegar numa ave mede as vizinhas dela. Meça as **duas** mais próximas da consulta em até 8 traços", "You're at **A** and can only fly along links. Reaching a bird measures her neighbours. Measure the **two** nearest to the query in at most 8 strokes"),
        [(8, 60, "A"), (22, 44, "B"), (40, 54, "C"), (58, 52, "D"), (66, 36, "E"), (84, 52, "F"), (90, 34, "G"), (80, 20, "H"), (70, 14, "I"), (48, 20, "J"), (28, 18, "K"), (88, 10, "L"), (12, 24, "M")], (74, 27), 2, [2, 3, 5, 6],
        L("E está a 12, melhor que todas as ligadas a ela, e não leva a lugar nenhum: é o beco. Quem parou ali perdeu H, a 9,2. Foi preciso voltar a D e seguir por F, que parecia pior.", "E is at 12, better than everyone linked to her, and leads nowhere: that's the dead end. Anyone who stopped there missed H, at 9.2. You had to go back to D and follow F, which looked worse."),
        [L("Vá sempre para a ligada mais próxima da consulta. E quando não houver mais nenhuma?", "Always go to the linked bird nearest the query. And when there isn't one?"), L("Saindo de D, há duas opções. Uma é beco. Volte e tente a outra.", "From D there are two options. One is a dead end. Go back and try the other.")],
        modo="caminhos", max=8, inicio=0, ligacoes=[[0, 1], [0, 2], [1, 10], [10, 9], [2, 3], [3, 4], [3, 5], [5, 6], [6, 7], [7, 8], [8, 9], [7, 11], [1, 12], [12, 10]],
        porqueFalta=L("Se ninguém em volta está mais perto, volte à última bifurcação e siga pela outra ave.", "If nobody around is nearer, go back to the last fork and follow the other bird."), porqueDemais=L("Você passou por aves que se afastavam da consulta. Recomece e siga sempre a mais próxima.", "You went through birds leading away from the query. Start over and always follow the nearest.")),
     ordenar(L("O índice mais usado hoje, o **HNSW**, empilha grafos em andares. Ponha a busca em ordem", "The most used index today, **HNSW**, stacks graphs in layers. Put the search in order"),
        [L("Entrar pelo andar de cima, que tem poucos textos e saltos longos", "Enter at the top layer, with few texts and long hops"), L("Andar até ninguém em volta estar mais perto", "Walk until nobody around is nearer"), L("Descer um andar, no mesmo texto, e continuar", "Drop one layer, at the same text, and carry on"), L("No andar de baixo, com todos os textos, guardar uma lista de candidatos", "At the bottom, with every text, keep a list of candidates"), L("Devolver os k melhores da lista", "Return the best k on the list")],
        L("Os andares de cima são a estrada; o de baixo, as ruas do bairro. HNSW quer dizer “mundo pequeno navegável em hierarquia”.", "The upper layers are the motorway; the bottom one, the streets. HNSW stands for “hierarchical navigable small world”."),
        [L("Primeiro os saltos longos, depois os curtos.", "Long hops first, then short ones."), L("A lista de candidatos só aparece no andar de baixo.", "The candidate list only appears on the bottom layer.")])],
    escolha(L("Uma ave não tem **nenhuma** ligação chegando até ela. O que acontece nas buscas?", "A bird has **no** links leading to her. What happens in searches?"),
        [(L("É achada só quando é a mais próxima de todas", "She's found only when she's the nearest of all"), False, L("Ser a mais próxima não ajuda se não há caminho.", "Being nearest doesn't help if there's no path.")),
         (L("Nunca é achada, por mais perto que esteja da consulta", "She's never found, however near the query she is"), True, L("O grafo só vê quem é alcançável. Por isso a criação do índice cuida das ligações.", "The graph only sees who can be reached. That's why building the index takes care over links.")),
         (L("Atrasa todas as buscas, porque precisa ser verificada", "She slows every search, because she has to be checked"), False, L("Ninguém passa por ela, nem para verificar.", "Nobody passes by her, not even to check."))],
        L("O texto está na tabela, uma busca comum acha, e a busca vetorial não. Só o acerto medido contra a busca exata denuncia isso.", "The text is in the table, an ordinary search finds it, and vector search doesn't. Only recall measured against exact search gives it away."),
        [L("Como se chega a uma ave no grafo?", "How do you reach a bird in the graph?"), L("Sem ponte, a ilha não recebe visita.", "With no bridge, the island gets no visitors.")]),
    L("O grafo salta de vizinha em vizinha. Para sair de um beco, a busca guarda outros candidatos.", "The graph hops from neighbour to neighbour. To get out of a dead end, the search keeps other candidates."),
    [escolha(L("O que é um beco (mínimo local) na busca em grafo?", "What is a dead end (local minimum) in graph search?"),
        [(L("Um texto sem nenhuma ligação no grafo", "A text with no links in the graph"), False, L("Esse nem seria visitado.", "That one wouldn't even be visited.")),
         (L("Um texto repetido, que faz a busca andar em círculo", "A repeated text that makes the search go in circles"), False, L("A busca marca quem já foi visto.", "The search marks who's been seen.")),
         (L("Um texto melhor só que os seus vizinhos", "A text better only than its neighbours"), True, L("Quem só anda para melhorar para ali.", "Anyone who only moves to improve stops there."))],
        L("Melhor em volta não quer dizer melhor de todos.", "Best around doesn't mean best of all."),
        [L("Lembre da ave E.", "Remember bird E."), L("Local quer dizer em volta.", "Local means nearby.")])]))

M.append(missao("m09b", L("A lista no bolso", "The list in your pocket"), "tico",
    L("Descobri o truque da Mestra! Ela não voa direto: leva no bolso uma **lista** das melhores aves que viu pelo caminho. Bateu num beco? Tira o próximo nome da lista. Eu ando sem bolso…",
      "I found out the Master's trick! She doesn't fly straight: she carries a **list** in her pocket of the best birds she's seen on the way. Hits a dead end? She pulls the next name. I fly without pockets…"),
    L("O tamanho dessa lista se chama **ef**.\n- ef = 1: anda só para melhorar. Rápido, e cai em beco.\n- ef maior: guarda mais candidatos, explora mais, acerta mais e mede mais.\nA busca para quando o próximo candidato da fila está mais longe que o **pior** da lista cheia. Aí não vale a pena continuar.\nNo pgvector: `SET hnsw.ef_search = 100;`. O valor de fábrica é 40, e a busca nunca devolve mais textos que isso.",
      "The size of that list is called **ef**.\n- ef = 1: only moves to improve. Fast, and gets stuck.\n- a larger ef: keeps more candidates, explores more, finds more and measures more.\nThe search stops when the next candidate in line is farther than the **worst** on a full list. Then it isn't worth going on.\nIn pgvector: `SET hnsw.ef_search = 100;`. The default is 40, and the search never returns more texts than that."),
    [termo("ef", L("Tamanho da lista de candidatos durante a busca (ou durante a criação do índice).", "Size of the candidate list during the search (or while building the index).")),
     termo(L("Fila de prioridade", "Priority queue"), L("Fila em que sai primeiro o melhor, e não quem chegou antes.", "A queue where the best leaves first, not whoever arrived first."))],
    [python(L("O Tico só anda para melhorar. Dê a ele a lista de tamanho `ef`: pare apenas quando o candidato for pior que o pior da lista **cheia**", "Tico only moves to improve. Give him a list of size `ef`: stop only when the candidate is worse than the worst on a **full** list"), "andar.py", """
import heapq
import numpy as np

def andar(consulta, base, ligacoes, inicio, ef):
    def d(i):
        return float(np.linalg.norm(base[i] - consulta))
    fila = [(d(inicio), inicio)]
    melhor = [(d(inicio), inicio)]
    vistos = {inicio}
    while fila:
        distancia, atual = heapq.heappop(fila)
        if distancia > melhor[0][0]:
            break
        for i in ligacoes[atual]:
            if i not in vistos:
                vistos.add(i)
                heapq.heappush(fila, (d(i), i))
                melhor = sorted(melhor + [(d(i), i)])[:ef]
    return [i for distancia, i in melhor], len(vistos)
""", [caso(L("Com ef = 1, para no beco", "With ef = 1, it stops at the dead end"), "import numpy as np\nbase = np.array([[8, 60], [22, 44], [40, 54], [58, 52], [66, 36], [84, 52], [90, 34], [80, 20], [70, 14]]) * 1.0\nligacoes = [[1, 2], [0], [0, 3], [2, 4, 5], [3], [3, 6], [5, 7], [6, 8], [7]]\ndef test_beco():\n    assert andar(np.array([74.0, 27.0]), base, ligacoes, 0, 1)[0] == [4]"),
      caso(L("Com ef = 3, sai do beco e acha a melhor", "With ef = 3, it gets out and finds the best"), "import numpy as np\nbase = np.array([[8, 60], [22, 44], [40, 54], [58, 52], [66, 36], [84, 52], [90, 34], [80, 20], [70, 14]]) * 1.0\nligacoes = [[1, 2], [0], [0, 3], [2, 4, 5], [3], [3, 6], [5, 7], [6, 8], [7]]\ndef test_sai():\n    assert andar(np.array([74.0, 27.0]), base, ligacoes, 0, 3)[0][0] == 7", porque=L("A parada compara com o **melhor** (`melhor[0]`). Compare com o **pior** (`melhor[-1]`), e só quando a lista já tiver `ef` nomes.", "The stopping rule compares with the **best** (`best[0]`). Compare with the **worst** (`best[-1]`), and only once the list holds `ef` names.")),
      caso(L("Não visita a base toda quando não precisa", "Doesn't visit the whole base when it needn't"), "import numpy as np\ndef test_fila():\n    base = np.arange(200)[:, None] * 1.0\n    ligacoes = [[j for j in (i - 1, i + 1) if 0 <= j < 200] for i in range(200)]\n    ids, n = andar(np.array([10.0]), base, ligacoes, 0, 3)\n    assert ids[0] == 10 and n < 20", porque=L("Tirar a parada também acharia a melhor, mas visitando todo mundo.", "Removing the stopping rule would also find the best, but by visiting everyone."))],
     """
import heapq
import numpy as np

def andar(consulta, base, ligacoes, inicio, ef):
    def d(i):
        return float(np.linalg.norm(base[i] - consulta))
    fila = [(d(inicio), inicio)]
    melhor = [(d(inicio), inicio)]
    vistos = {inicio}
    while fila:
        distancia, atual = heapq.heappop(fila)
        if len(melhor) == ef and distancia > melhor[-1][0]:
            break
        for i in ligacoes[atual]:
            if i not in vistos:
                vistos.add(i)
                heapq.heappush(fila, (d(i), i))
                melhor = sorted(melhor + [(d(i), i)])[:ef]
    return [i for distancia, i in melhor], len(vistos)
""", L("Este é o coração do andar de baixo do HNSW. O resto é como as ligações são criadas.", "This is the heart of HNSW's bottom layer. The rest is how the links get built."),
     [L("Hoje ele desiste assim que o próximo candidato é pior que o melhor. Muito cedo.", "Right now it gives up as soon as the next candidate is worse than the best. Too early."), L("Troque a condição por `if len(melhor) == ef and distancia > melhor[-1][0]:`.", "Change the condition to `if len(best) == ef and distance > best[-1][0]:`.")]),
     numero(L("Uma busca no pgvector com índice HNSW usa `ef_search = 40` (o de fábrica, sem busca iterativa) e `LIMIT 100`. A tabela tem 1 milhão de textos. No máximo quantas linhas voltam?", "A pgvector search with an HNSW index uses `ef_search = 40` (the default, without iterative scanning) and `LIMIT 100`. The table has 1 million texts. At most how many rows come back?"), 40,
        L("A lista tem 40 lugares, e o que não coube nela não existe para a busca. Para devolver 100, o ef precisa ser de 100 para cima.", "The list has 40 places, and what doesn't fit doesn't exist for the search. To return 100, ef has to be 100 or more."),
        [L("De onde saem os resultados finais?", "Where do the final results come from?"), L("Da lista de candidatos. Quantos cabem nela?", "From the candidate list. How many fit?")], tolerancia=.4, unidade=L("linhas", "rows"))],
    escolha(L("Subir o ef de 40 para 400 levou o acerto de 99,3% para 99,5% e o tempo ficou seis vezes maior. O que fazer?", "Raising ef from 40 to 400 took recall from 99.3% to 99.5% and made searches six times slower. What do you do?"),
        [(L("Ficar com 400, porque mais acerto é sempre melhor", "Keep 400, because more recall is always better"), False, L("Dois décimos por seis vezes o tempo: quem usa sente só a demora.", "Two tenths for six times the time: users only feel the wait.")),
         (L("Voltar a 40 e procurar os erros em outro lugar", "Go back to 40 and look for errors elsewhere"), True, L("O índice já entrega quase tudo. O que falta em qualidade está no texto ou no modelo.", "The index already delivers nearly everything. Whatever quality is missing lies in the text or the model.")),
         (L("Baixar para 1, porque o acerto quase não depende do ef", "Drop to 1, because recall barely depends on ef"), False, L("Lá em cima quase não depende. Embaixo, depende muito.", "At the top it barely does. At the bottom, it does a lot."))],
        L("A curva achata. Depois do joelho, cada décimo custa caro e ninguém percebe.", "The curve flattens. Past the knee, each tenth costs a lot and nobody notices."),
        [L("Compare o ganho com o preço.", "Compare the gain with the price."), L("O que o índice ainda pode melhorar em 0,7%?", "How much can the index still improve within 0.7%?")]),
    L("O ef é o tamanho da lista de candidatos: maior acerta mais e mede mais. Ele nunca pode ser menor que o k.", "ef is the size of the candidate list: larger finds more and measures more. It can never be smaller than k."),
    [escolha(L("Você quer os 50 mais próximos num índice HNSW. Qual é o menor ef que faz sentido?", "You want the 50 nearest from an HNSW index. What's the smallest ef that makes sense?"),
        [("50", True, L("Menor que isso, faltam lugares na lista.", "Below that, the list runs out of places.")), ("1", False, L("Só voltaria um resultado.", "Only one result would come back.")), ("10", False, L("Só voltariam 10.", "Only 10 would come back."))],
        L("E, na prática, um pouco acima de k, para ter folga contra becos.", "And in practice a bit above k, to have slack against dead ends."),
        [L("Os resultados saem da lista.", "The results come from the list."), L("Quantos lugares ela precisa ter?", "How many places does it need?")])]))

M.append(missao("m09c", L("Pontes custam papel", "Bridges cost paper"), "garca",
    L("Mais pontes, menos becos. Mas cada ponte é tinta gasta para sempre: ocupa memória, haja pergunta ou não. O Tico quer ponte entre todo mundo. Mostre a ele a conta.",
      "More bridges, fewer dead ends. But each bridge is ink spent for good: it takes memory whether questions come or not. Tico wants a bridge between everyone. Show him the bill."),
    L("Dois botões, em momentos diferentes:\n- **M** (na criação): quantas ligações cada texto pode ter. Mais ligações, menos becos, mais memória e criação mais lenta. Mudar pede recriar o índice.\n- **ef** (na busca): tamanho da lista. Muda a cada consulta.\nNo pgvector: `USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64)`. O `ef_construction` é a lista usada ao **criar** as ligações.",
      "Two dials, at different moments:\n- **M** (at creation): how many links each text may have. More links, fewer dead ends, more memory and a slower build. Changing it means rebuilding the index.\n- **ef** (at search time): the size of the list. It changes per query.\nIn pgvector: `USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64)`. `ef_construction` is the list used while **building** the links."),
    [termo("M", L("Máximo de ligações por texto em cada andar. No andar de baixo costuma ser o dobro.", "Maximum links per text on each layer. The bottom layer usually allows twice that.")),
     termo("ef_construction", L("Tamanho da lista de candidatos ao criar o índice. Maior: ligações melhores e criação mais lenta.", "Size of the candidate list while building the index. Larger: better links and a slower build."))],
    [bancada(L("Chegue a 95% de acerto medindo no máximo 31% dos textos", "Reach 95% recall while measuring at most 31% of the texts"), "caminhos",
        [param("M", L("Ligações na criação (M)", "Links at creation (M)"), [op(4, "4"), op(8, "8"), op(16, "16")]), param("ef", L("Lista na busca (ef)", "List at search (ef)"), [op(10, "10"), op(20, "20"), op(40, "40"), op(80, "80")])], ["acerto", "trabalho", "ligacoes"],
        [{"M": 16, "ef": 40}, {"M": 8, "ef": 20}],
        L("Com M = 8 e ef = 20: 97% de acerto medindo 30%. Com M = 4 e ef = 40 também dá, com metade das ligações. Mais de um caminho cumpre a meta, e aí a memória desempata.", "With M = 8 and ef = 20: 97% recall, measuring 30%. M = 4 with ef = 40 also works, with half the links. More than one route meets the goal, and memory breaks the tie."),
        [L("Fixe um M e suba o ef aos poucos.", "Fix an M and raise ef gradually."), L("Com M = 16, só a menor lista cabe no limite de trabalho. Com M menor, dá para usar uma lista maior.", "With M = 16, only the smallest list fits the work limit. With a smaller M you can afford a longer one.")],
        metas=[meta(L("Acerto de 95% ou mais", "Recall of 95% or more"), "acerto", ">=", .95, L("Aumente a lista (ef) ou as ligações (M).", "Raise the list (ef) or the links (M).")), meta(L("No máximo 31% da base medida", "At most 31% of the base measured"), "trabalho", "<=", .31, L("Trabalho demais: diminua a lista ou as ligações.", "Too much work: shrink the list or the links."))], graf="curva",
        contexto=nota(L("São só 624 textos. Numa base tão pequena, o grafo mede uma parte grande dela. Com milhões, a mesma busca mede bem menos de 1%.", "It's only 624 texts. On such a small base, the graph measures a large share. With millions, the same search measures well under 1%."))),
     classificar(L("Qual botão resolve cada situação?", "Which dial fixes each situation?"),
        [("ef", L("ef, na busca", "ef, at search")), ("m", L("M, recriando", "M, rebuilding")), ("n", L("Nenhum dos dois", "Neither"))],
        [(L("Uma tela interna pode esperar mais e quer acerto maior", "An internal screen can wait longer and wants higher recall"), "ef"), (L("Mesmo com lista enorme, há textos que nunca aparecem", "Even with a huge list, some texts never show up"), "m"), (L("As ligações não cabem mais na memória do servidor", "The links no longer fit in the server's memory"), "m"), (L("O primeiro resultado é o mais próximo, mas não responde à pergunta", "The first result is the nearest, but doesn't answer the question"), "n")],
        L("O último caso não é do índice: ele achou o mais próximo, como pedido. O defeito está no modelo, no texto ou na pergunta.", "The last case isn't about the index: it found the nearest, as asked. The fault lies in the model, the text or the question."),
        [L("O que dá para mudar sem recriar nada?", "What can you change without rebuilding anything?"), L("Se o mais próximo já veio, o índice fez a parte dele.", "If the nearest did come, the index did its part.")])],
    escolha(L("A base tem 40 mil textos e recebe 10 buscas por minuto. A busca exata leva 15 milissegundos. Qual índice você cria?", "The base has 40 thousand texts and gets 10 searches a minute. Exact search takes 15 milliseconds. Which index do you create?"),
        [(L("HNSW, por ser o de maior acerto entre os aproximados", "HNSW, for having the best recall of the approximate ones"), False, L("Ainda assim erra mais que a exata, e custa memória e manutenção.", "It still misses more than exact search, and costs memory and upkeep.")),
         (L("Por enquanto nenhum: a exata é rápida e não erra", "None for now: exact search is fast and misses nothing"), True, L("Índice é remédio para lentidão. Aqui ninguém está esperando.", "An index is medicine for slowness. Nobody's waiting here.")),
         (L("IVF, por gastar menos memória que os outros índices", "IVF, for using less memory than other indexes"), False, L("Menos memória que o HNSW, e mais que não ter índice.", "Less memory than HNSW, and more than having no index."))],
        L("Sem índice, o pgvector faz busca exata. Comece por ela, meça, e crie o índice quando o tempo incomodar.", "With no index, pgvector does exact search. Start there, measure, and create an index when time becomes a problem."),
        [L("Que problema o índice resolveria aqui?", "What problem would the index solve here?"), L("15 milissegundos, 10 vezes por minuto.", "15 milliseconds, 10 times a minute.")]),
    L("M se decide na criação e custa memória; ef se ajusta na busca e custa tempo. E, se a busca exata dá conta, não crie índice.", "M is set at creation and costs memory; ef is tuned at search and costs time. And if exact search is enough, don't create an index."),
    [escolha(L("Você quer mais acerto **agora**, sem recriar o índice HNSW. O que muda?", "You want more recall **now**, without rebuilding the HNSW index. What do you change?"),
        [(L("O M, para cada texto ganhar ligações", "M, so each text gains links"), False, L("Isso pede recriar o índice.", "That requires a rebuild.")),
         (L("O ef_construction, para a lista crescer", "ef_construction, so the list grows"), False, L("Ele só age na criação.", "It only acts at build time.")),
         (L("O ef da busca, para guardar mais candidatos", "The search ef, to keep more candidates"), True, L("Vale já na próxima consulta.", "It applies from the very next query."))],
        L("Só o ef da busca muda sem mexer no índice.", "Only the search ef changes without touching the index."),
        [L("Quais botões agem na criação?", "Which dials act at build time?"), L("Sobra um.", "One is left.")])], desafio=True))
