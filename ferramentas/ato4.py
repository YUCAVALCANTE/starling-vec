"""Parte 4, Papel: Tinta rala, Estações e Revoada."""
from conteudo import *
M = []

# ================= 10 Tinta rala =================
M.append(missao("m10a", L("Quanto pesa um bando", "How much a flock weighs"), "garca",
    L("Cada ave que pinto gasta 384 gotas de tinta. Com mil aves, ninguém repara. Com um milhão, o tinteiro seca. Antes de comprar mais tinta, faça a conta. E pergunte se a gota precisa ser tão cheia.",
      "Every bird I paint takes 384 drops of ink. With a thousand birds, nobody notices. With a million, the inkwell runs dry. Before buying more ink, do the sum. And ask whether the drops need to be so full."),
    L("A memória dos vetores é uma multiplicação: **textos × números × bytes por número**.\nCada número costuma usar 4 bytes (`float32`). Dá para gastar menos:\n- `float16`: 2 bytes;\n- `int8`: 1 byte;\n- 1 bit: só o sinal, positivo ou negativo. 8 números cabem em 1 byte.\nAlém dos vetores, o índice ocupa espaço (as ligações do HNSW, por exemplo), e os textos também. Para buscar rápido, vetores e índice precisam caber na memória do servidor.\nNo pgvector há `halfvec` (2 bytes) e `bit` (1 bit), mas não há vetor de 1 byte. Bancos dedicados costumam ter. Cuidado: no PostgreSQL, `int8` é um número inteiro de 8 bytes. Outro limite: o índice aceita `vector` de até 2.000 números, ou `halfvec` de até 4.000.",
      "Vector memory is a multiplication: **texts × numbers × bytes per number**.\nEach number usually takes 4 bytes (`float32`). You can spend less:\n- `float16`: 2 bytes;\n- `int8`: 1 byte;\n- 1 bit: only the sign, positive or negative. 8 numbers fit in 1 byte.\nBesides the vectors, the index takes space (HNSW's links, for instance), and so do the texts. For fast search, vectors and index need to fit in the server's memory.\npgvector has `halfvec` (2 bytes) and `bit` (1 bit), but no 1-byte vector. Dedicated databases usually do. Careful: in PostgreSQL, `int8` is an 8-byte integer. Another limit: an index accepts `vector` up to 2,000 numbers, or `halfvec` up to 4,000."),
    [termo(L("Quantização", "Quantisation"), L("Guardar cada número com menos bits, aceitando um arredondamento.", "Storing each number with fewer bits, accepting some rounding.")),
     termo("float32", L("Número com casas decimais em 4 bytes. É o formato comum dos embeddings.", "A number with decimals in 4 bytes. The usual format for embeddings."))],
    [numero(L("Um milhão de textos, vetores de 384 números, 4 bytes cada. Quantos GB só de vetores? (1 GB = 1 bilhão de bytes)", "One million texts, vectors of 384 numbers, 4 bytes each. How many GB of vectors alone? (1 GB = 1 billion bytes)"), 1.536,
        L("1.000.000 × 384 × 4 = 1.536.000.000 bytes, ou 1,54 GB. Cabe num notebook. Com 1.536 números por vetor seriam 6,1 GB, e com 100 milhões de textos, mais de 600.", "1,000,000 × 384 × 4 = 1,536,000,000 bytes, or 1.54 GB. That fits on a laptop. With 1,536 numbers per vector it would be 6.1 GB, and with 100 million texts, over 600."),
        [L("Quantos bytes tem um vetor? 384 × 4.", "How many bytes in one vector? 384 × 4."), L("Cada vetor tem 1.536 bytes. Multiplique por um milhão.", "Each vector is 1,536 bytes. Multiply by a million.")], tolerancia=.04, unidade="GB"),
     classificar(L("Vetor de 384 números: quanto ocupa em cada formato?", "A vector of 384 numbers: how much does it take in each format?"),
        [("768", "768 bytes"), ("384", "384 bytes"), ("48", "48 bytes")],
        [("float16", "768"), ("int8", "384"), (L("1 bit por número", "1 bit per number"), "48"), (L("`halfvec` do pgvector (2 bytes por número)", "pgvector's `halfvec` (2 bytes per number)"), "768"), (L("Um oitavo de byte por número", "An eighth of a byte per number"), "48")],
        L("De 1.536 bytes para 48: 32 vezes menos. A pergunta é o que se perde no caminho, e a bancada da terceira missão responde.", "From 1,536 bytes to 48: 32 times less. The question is what gets lost along the way, and the third mission's bench answers it."),
        [L("Multiplique 384 pelos bytes de cada número.", "Multiply 384 by the bytes per number."), L("1 bit: 384 ÷ 8.", "1 bit: 384 ÷ 8.")])],
    escolha(L("Os vetores ocupam 1,5 GB. O servidor tem 2 GB de memória e o índice HNSW, que no pgvector guarda uma cópia dos vetores além das ligações, precisa de outro tanto. As buscas estão levando segundos. O que provavelmente acontece?", "The vectors take 1.5 GB. The server has 2 GB of memory and the HNSW index, which in pgvector keeps a copy of the vectors as well as the links, needs about as much again. Searches are taking seconds. What's probably going on?"),
        [(L("O índice não cabe na memória, e cada salto lê o disco", "The index doesn't fit in memory, and each hop reads the disk"), True, L("O grafo salta para lugares espalhados. No disco, cada salto custa muito mais.", "The graph hops to scattered places. On disk, each hop costs far more.")),
         (L("O modelo ficou lento, porque os vetores aumentaram", "The model got slow, because the vectors grew"), False, L("O modelo só transforma a pergunta. Os vetores guardados não passam por ele.", "The model only turns the question into a vector. Stored vectors don't go through it.")),
         (L("O cosseno é lento, e trocar por Manhattan resolveria", "Cosine is slow, and switching to Manhattan would fix it"), False, L("A conta de uma distância leva bem menos de um microssegundo em qualquer das duas.", "Computing one distance takes well under a microsecond with either."))],
        L("Antes de ajustar botões, confira se tudo cabe. Reduzir o tamanho dos vetores pode render mais que qualquer ef.", "Before tuning dials, check that everything fits. Shrinking the vectors may pay off more than any ef."),
        [L("Some o que precisa ficar na memória.", "Add up what has to be in memory."), L("1,5 GB de vetores e mais um tanto igual de índice, em 2 GB.", "1.5 GB of vectors plus about as much of index, in 2 GB.")]),
    L("Memória = textos × números × bytes. Faça essa conta antes de escolher o banco, o modelo ou o servidor.", "Memory = texts × numbers × bytes. Do that sum before choosing the database, the model or the server."),
    [escolha(L("Trocar float32 por int8 faz a memória dos vetores…", "Switching from float32 to int8 makes vector memory…"),
        [(L("cair pela metade", "drop by half"), False, L("Metade seria float16.", "Half would be float16.")),
         (L("cair para um quarto", "drop to a quarter"), True, L("De 4 bytes para 1.", "From 4 bytes to 1.")),
         (L("cair para um oitavo", "drop to an eighth"), False, L("Um oitavo seriam 4 bits por número.", "An eighth would be 4 bits per number."))],
        L("4 bytes viram 1 byte.", "4 bytes become 1."),
        [L("Quantos bits tem um float32? E um int8?", "How many bits in a float32? And an int8?"), "32 → 8"])]))

M.append(missao("m10b", L("Arredondar cada gota", "Rounding every drop"), "tico",
    L("Diminuir a tinta é fácil: arredonda tudo! Peguei 0,31 e escrevi 0. Peguei 0,48 e escrevi 0. Peguei 0,02… 0 também. Pronto, ficou levinho! …Por que todas as aves são iguais agora?",
      "Using less ink is easy: round everything! I took 0.31 and wrote 0. Took 0.48, wrote 0. Took 0.02… 0 as well. There, nice and light! …Why are all the birds the same now?"),
    L("Antes de arredondar, é preciso **esticar** a faixa dos números até encher o espaço disponível. Um `int8` guarda de −127 a 127:\n- ache o maior valor, sem o sinal: digamos 0,5;\n- a **escala** é 0,5 ÷ 127;\n- cada número vira “quantas escalas cabem nele”, arredondado.\nPara voltar, multiplique pela escala. O erro de cada número é de no máximo **meia escala**.",
      "Before rounding, you have to **stretch** the numbers' range to fill the space available. An `int8` holds −127 to 127:\n- find the largest value, ignoring sign: say 0.5;\n- the **scale** is 0.5 ÷ 127;\n- each number becomes “how many scales fit in it”, rounded.\nTo go back, multiply by the scale. Each number's error is at most **half a scale**."),
    [termo(L("Escala", "Scale"), L("O tamanho de cada degrau do arredondamento.", "The size of each rounding step.")),
     termo(L("Erro de quantização", "Quantisation error"), L("A diferença entre o número original e o que volta depois de comprimir.", "The difference between the original number and what comes back after compressing."))],
    [python(L("Comprima para `int8` usando a escala. `abrir` já está pronta e faz a volta", "Compress to `int8` using the scale. `unpack` is ready and does the way back"), "comprimir.py", """
import numpy as np

def comprimir(base):
    escala = np.max(np.abs(base)) / 127
    codigos = np.round(base).astype(np.int8)
    return codigos, escala

def abrir(codigos, escala):
    return codigos.astype(np.float32) * escala
""", [caso(L("O maior valor vira 127", "The largest value becomes 127"), "import numpy as np\ndef test_maior():\n    codigos, escala = comprimir(np.array([[0.5, -0.25, 0.0]]))\n    assert codigos.tolist() == [[127, -64, 0]] or codigos.tolist() == [[127, -63, 0]]", porque=L("0,5 arredondado direto vira 0. Divida pela escala antes de arredondar.", "0.5 rounded directly becomes 0. Divide by the scale before rounding.")),
      caso(L("O erro fica abaixo de meia escala", "The error stays below half a scale"), "import numpy as np\ndef test_erro():\n    base = np.random.default_rng(3).normal(size=(100, 384)).astype(np.float32)\n    codigos, escala = comprimir(base)\n    assert np.max(np.abs(abrir(codigos, escala) - base)) <= escala * 0.51"),
      caso(L("Ocupa um quarto da memória", "Takes a quarter of the memory"), "import numpy as np\ndef test_memoria():\n    base = np.random.default_rng(3).normal(size=(100, 384)).astype(np.float32)\n    assert comprimir(base)[0].nbytes * 4 == base.nbytes")],
     """
import numpy as np

def comprimir(base):
    escala = np.max(np.abs(base)) / 127
    codigos = np.round(base / escala).astype(np.int8)
    return codigos, escala

def abrir(codigos, escala):
    return codigos.astype(np.float32) * escala
""", L("Uma escala só para tudo é a versão mais simples. Os bancos costumam usar uma por coluna, ou cortar os valores extremos, para não desperdiçar degraus.", "One scale for everything is the simplest version. Databases often use one per column, or clip extreme values, so as not to waste steps."),
     [L("`base / escala` transforma o maior valor em 127.", "`base / scale` turns the largest value into 127."), L("Arredonde depois de dividir: `np.round(base / escala)`.", "Round after dividing: `np.round(base / scale)`.")]),
     escolha(L("Na base há um único texto com defeito: um dos números dele é 50, enquanto todos os outros ficam entre −0,3 e 0,3. O que acontece com o int8 de escala única?", "The base has a single faulty text: one of its numbers is 50, while all others lie between −0.3 and 0.3. What happens to a single-scale int8?"),
        [(L("Só o texto com defeito perde qualidade na busca", "Only the faulty text loses search quality"), False, L("A escala é de todos, então o estrago também.", "The scale is shared by all, so the damage is too.")),
         (L("Quase todos os números da base viram −1, 0 ou 1", "Almost every number in the base becomes −1, 0 or 1"), True, L("A escala vira 50 ÷ 127 = 0,39. O que é 0,3 perto disso? No máximo um degrau.", "The scale becomes 50 ÷ 127 = 0.39. What's 0.3 next to that? One step at most.")),
         (L("O valor 50 é cortado sozinho e nada mais muda", "The value 50 gets clipped by itself and nothing else changes"), False, L("Só se alguém programar o corte. Aqui, o maior valor manda na escala.", "Only if someone codes the clipping. Here, the largest value rules the scale."))],
        L("Um valor extremo rouba todos os degraus. Confira o máximo e o mínimo antes de comprimir, e procure de onde veio o 50.", "One extreme value steals all the steps. Check max and min before compressing, and find out where that 50 came from."),
        [L("Quanto fica a escala com o maior valor igual a 50?", "What's the scale when the largest value is 50?"), L("Quantas escalas de 0,39 cabem em 0,3?", "How many scales of 0.39 fit in 0.3?")])],
    escolha(L("Base comprimida com a escala 0,004. Chega uma consulta em float32. Como comparar os dois?", "A base compressed with scale 0.004. A query arrives in float32. How do you compare them?"),
        [(L("Medir a consulta direto contra os códigos de −127 a 127", "Measure the query straight against the codes from −127 to 127"), False, L("São unidades diferentes: 0,2 contra 50.", "Those are different units: 0.2 against 50.")),
         (L("Pôr os dois na mesma unidade, usando a mesma escala", "Put both in the same unit, using the same scale"), True, L("Comprima a consulta com 0,004, ou abra os códigos multiplicando por 0,004.", "Compress the query with 0.004, or unpack the codes by multiplying by 0.004.")),
         (L("Calcular uma escala nova só para o vetor da consulta", "Work out a new scale just for the query vector"), False, L("Com outra escala, os degraus de um não são os do outro.", "With another scale, one's steps aren't the other's."))],
        L("De novo a regra do jogo: base e consulta passam pelo mesmo caminho.", "The game's rule again: base and query take the same path."),
        [L("O código 50 vale quanto na unidade original?", "What's code 50 worth in the original unit?"), "50 × 0,004 = 0,2"]),
    L("Estique até encher os degraus, arredonde e guarde a escala. O erro é de no máximo meia escala por número.", "Stretch to fill the steps, round, and store the scale. The error is at most half a scale per number."),
    [escolha(L("O que é preciso guardar junto dos códigos int8 para poder voltar aos valores?", "What must be stored with the int8 codes to get back to the values?"),
        [(L("A escala usada na compressão", "The scale used to compress"), True, L("Valor ≈ código × escala.", "Value ≈ code × scale.")),
         (L("Os vetores originais completos", "The full original vectors"), False, L("Ajudam a reordenar, mas não são necessários para a volta aproximada.", "They help with reranking, but aren't needed for the approximate way back.")),
         (L("A lista dos textos mais próximos", "The list of nearest texts"), False, L("Isso é resultado de busca.", "That's a search result."))],
        L("Sem a escala, 127 não quer dizer nada.", "Without the scale, 127 means nothing."),
        [L("Como se desfaz uma divisão?", "How do you undo a division?"), L("Multiplicando pelo mesmo número.", "Multiply by the same number.")])]))

M.append(missao("m10c", L("Rascunho e tinta fina", "Draft and fine ink"), "starling",
    L("Só com o sinal de cada número, mais e menos, eu ainda reconheço o bando. Erro algumas aves, é verdade. Então faço assim: o rascunho me dá cinquenta candidatas, e só nessas cinquenta eu olho os detalhes.",
      "With only the sign of each number, plus and minus, I can still recognise the flock. I do miss some birds. So this is what I do: the draft gives me fifty candidates, and only on those fifty do I look at the detail."),
    L("Compressão forte erra a **ordem**, mas costuma manter as vizinhas verdadeiras por perto da lista. Daí a busca em duas etapas:\n1. **Rascunho:** procurar com os vetores comprimidos e pegar mais candidatos do que o necessário.\n2. **Reordenar:** medir só esses com os vetores completos e ficar com os k melhores.\nOs vetores completos podem ficar no disco, porque só alguns são lidos por busca. Na memória fica o rascunho.",
      "Heavy compression gets the **order** wrong, but usually keeps the true neighbours near the top. Hence a two-stage search:\n1. **Draft:** search the compressed vectors and take more candidates than you need.\n2. **Rerank:** measure only those with the full vectors and keep the best k.\nThe full vectors can stay on disk, because only a few are read per search. Memory holds the draft."),
    [termo(L("Reordenar (rerank)", "Rerank"), L("Conferir os candidatos com uma medida melhor e refazer a ordem. O nome também vale para usar um segundo modelo, mais lento, que lê a pergunta e cada candidato juntos: ele melhora a relevância, e não o acerto do índice.", "Checking candidates with a better measure and redoing the order. The word also covers using a second, slower model that reads the question and each candidate together: it improves relevance, not index recall.")),
     termo(L("Distância de Hamming", "Hamming distance"), L("Em códigos de bits: em quantas posições os dois diferem.", "For bit codes: how many positions differ."))],
    [bancada(L("Guarde os vetores em no máximo 5% da memória e ainda acerte 97%", "Keep the vectors in at most 5% of the memory and still reach 97% recall"), "tinta",
        [param("bits", L("Bits por número no rascunho", "Bits per number in the draft"), [op(32, L("32 (completo)", "32 (full)")["pt"], "32 (full)"), op(8, "8"), op(4, "4"), op(1, "1")], curto=L("Bits", "Bits")), param("cand", L("Candidatos conferidos com o vetor completo", "Candidates checked with the full vector"), [op(0, "nenhum", "none"), op(20, "20"), op(50, "50"), op(100, "100")], ini=0, curto=L("Conferidos", "Checked"))], ["acerto", "memoria"],
        [{"bits": 8, "cand": 0}, {"bits": 1, "cand": 0}, {"bits": 1, "cand": 50}],
        L("1 bit sozinho acerta 65%. Conferindo 50 candidatos com o vetor completo, 98%, com 3% da memória. E olhe os 8 bits: 99% sem conferir nada, com um quarto do espaço. Muitas vezes esse é o melhor negócio, por ser o mais simples.", "1 bit alone gets 65%. Checking 50 candidates with the full vector gets 98%, in 3% of the memory. And look at 8 bits: 99% with no checking, in a quarter of the space. That's often the best deal, because it's the simplest."),
        [L("Só um formato cabe em 5% da memória.", "Only one format fits in 5% of the memory."), L("Com 1 bit, vá aumentando os candidatos conferidos.", "With 1 bit, raise the number of candidates checked.")],
        metas=[meta(L("Acerto de 97% ou mais", "Recall of 97% or more"), "acerto", ">=", .97, L("O rascunho sozinho erra a ordem. Confira mais candidatos.", "The draft alone gets the order wrong. Check more candidates.")), meta(L("No máximo 5% da memória", "At most 5% of the memory"), "memoria", "<=", .05, L("Ainda pesado: use menos bits.", "Still heavy: use fewer bits."))], graf="memoria",
        prever=prever(L("guardando só o sinal de cada número (1 bit), sem conferir, a busca acerta…", "keeping only each number's sign (1 bit), with no checking, the search gets…"), [L("quase nada", "almost nothing"), L("uns dois terços", "about two thirds"), L("quase tudo", "almost everything")], 1, L("384 sinais ainda dizem bastante sobre a direção do vetor.", "384 signs still say a lot about a vector's direction."))),
     cacar(L("Esta consulta faz o rascunho com bits e depois reordena. Mas a segunda etapa não melhora nada. Marque a linha com o defeito", "This query drafts with bits and then reranks. But the second stage improves nothing. Mark the faulty line"), "duas_etapas.sql", """
SELECT id, texto
FROM (
  SELECT id, texto, embedding
  FROM glossario
  ORDER BY binary_quantize(embedding)::bit(384) <~> binary_quantize($1)
  LIMIT 5
) AS candidatos
ORDER BY embedding <=> $1
LIMIT 5;
""", ["  LIMIT 5"], L("O rascunho entrega só 5 candidatos, e a segunda etapa escolhe 5 entre 5: muda a ordem, não a lista. Peça mais no rascunho, `LIMIT 50`, para as vizinhas verdadeiras terem chance de entrar.\nCom índice HNSW, suba também o `hnsw.ef_search` para 50 ou mais. E o rascunho precisa do próprio índice: `USING hnsw ((binary_quantize(embedding)::bit(384)) bit_hamming_ops)`.", "The draft hands over only 5 candidates, and the second stage picks 5 out of 5: it changes the order, not the list. Ask the draft for more, `LIMIT 50`, so the true neighbours have a chance to get in.\nWith an HNSW index, also raise `hnsw.ef_search` to 50 or more. And the draft needs its own index: `USING hnsw ((binary_quantize(embedding)::bit(384)) bit_hamming_ops)`."),
        [L("Quantos candidatos chegam à segunda etapa?", "How many candidates reach the second stage?"), L("Escolher 5 entre 5 não é escolher.", "Picking 5 out of 5 isn't picking.")],
        porques={"<~>": L("`<~>` é a distância de Hamming, a certa para bits.", "`<~>` is Hamming distance, the right one for bits."), "<=>": L("Aqui entra o vetor completo, com cosseno. É a etapa fina.", "Here the full vector comes in, with cosine. This is the fine stage.")})],
    escolha(L("Alguém apagou os vetores completos “porque o rascunho de 1 bit já funciona com reordenação”. O que se perde?", "Someone deleted the full vectors “because the 1-bit draft already works with reranking”. What's lost?"),
        [(L("Nada: os completos podem ser refeitos a partir dos bits", "Nothing: the full ones can be rebuilt from the bits"), False, L("O sinal não diz se o número era 0,01 ou 0,9.", "The sign doesn't say whether the number was 0.01 or 0.9.")),
         (L("Só espaço em disco, que era a intenção", "Only disk space, which was the point"), False, L("Perde-se também a segunda etapa.", "The second stage is lost too.")),
         (L("A própria reordenação, que lê os vetores completos", "Reranking itself, which reads the full vectors"), True, L("O acerto cai de 98% para 65%, e para recuperar é preciso passar todos os textos pelo modelo de novo.", "Recall falls from 98% to 65%, and to recover it every text has to go through the model again."))],
        L("A economia era de **memória**, não de disco. Os completos continuam existindo, só que num lugar mais barato.", "The saving was in **memory**, not disk. The full vectors still exist, just somewhere cheaper."),
        [L("Com que números a segunda etapa mede?", "Which numbers does the second stage measure with?"), L("Dá para voltar do sinal ao número?", "Can you get from the sign back to the number?")]),
    L("Rascunho leve para achar candidatos, vetor completo para decidir. Peça ao rascunho bem mais que k.", "A light draft to find candidates, the full vector to decide. Ask the draft for far more than k."),
    [escolha(L("Por que pedir 50 candidatos ao rascunho se você só quer 5?", "Why ask the draft for 50 candidates if you only want 5?"),
        [(L("Porque o banco devolve mais rápido listas maiores", "Because the database returns longer lists faster"), False, L("Lista maior dá um pouco mais de trabalho.", "A longer list is slightly more work.")),
         (L("Porque as certas podem estar fora do lugar", "Because the right ones may be out of place"), True, L("A compressão troca a ordem. Com folga, elas entram e a segunda etapa arruma.", "Compression shuffles the order. With slack, they get in and the second stage sorts them out.")),
         (L("Porque a pessoa pode querer ver mais resultados", "Because the person may want to see more results"), False, L("Quem usa continua vendo 5.", "The user still sees 5."))],
        L("A folga compra acerto.", "Slack buys recall."),
        [L("O que a compressão estraga: os valores ou a lista?", "What does compression spoil: the values or the list?"), L("A sétima do rascunho pode ser a primeira de verdade.", "The draft's seventh may be the true first.")])], desafio=True))

# ================= 11 Estações =================
M.append(missao("m11a", L("Só os textos deste assunto", "Only texts on this subject"), "tico",
    L("Pediram cinco textos sobre **testes**. Peguei os dez mais próximos, joguei fora os de outros assuntos e sobrou… um. Um! Eu pedi dez, juro. Cadê os outros?",
      "They asked for five texts about **testing**. I took the ten nearest, threw out the ones on other subjects and had… one left. One! I asked for ten, I swear. Where are the rest?"),
    L("Na vida real a pergunta vem com condição: só deste cliente, só deste ano, só o que eu posso ver. Há três momentos para filtrar:\n- **Depois:** busca os mais próximos e joga fora o que não vale. Pode sobrar pouco, ou nada.\n- **Antes:** separa quem vale e mede todos eles. Exato. Bom quando o filtro deixa poucos.\n- **Junto:** o índice anda e só guarda quem vale. Rápido, e pode perder vizinhas se o que vale é raro.\nPermissão de acesso é filtro também, e precisa estar **na consulta**, nunca só na tela.",
      "In real life the question comes with a condition: only this customer, only this year, only what I'm allowed to see. There are three moments to filter:\n- **After:** find the nearest and discard what doesn't qualify. Little may be left, or nothing.\n- **Before:** set aside whoever qualifies and measure them all. Exact. Good when the filter leaves few.\n- **During:** the index walks and keeps only what qualifies. Fast, and may miss neighbours when matches are rare.\nAccess permission is a filter too, and has to be **in the query**, never just on the screen."),
    [termo(L("Metadado", "Metadata"), L("Dado comum guardado junto do vetor: assunto, data, dono, idioma.", "Ordinary data stored next to the vector: subject, date, owner, language.")),
     termo(L("Seletividade", "Selectivity"), L("Que parte da base passa pelo filtro. 1% é um filtro bem seletivo.", "What share of the base passes the filter. 1% is a very selective filter."))],
    [bancada(L("Busque os 5 mais próximos entre os textos de **testes**, que são 1 em cada 10. Compare os três momentos e termine com 5 de 5 voltando, sem perder vizinha", "Search for the 5 nearest among the **testing** texts, 1 in every 10. Compare the three moments and finish with 5 of 5 returned and no neighbour missed"), "filtro",
        [param("modo", L("Quando filtrar", "When to filter"), [op("depois", "Depois de buscar 10", "After fetching 10"), op("junto", "Junto com o índice", "During the index search"), op("antes", "Antes de medir", "Before measuring")])], ["voltam", "acerto", "trabalho"],
        [{"modo": "depois"}, {"modo": "junto"}, {"modo": "antes"}],
        L("Depois: voltam 0,7 de 5, em média. Junto: 69% das vizinhas. Antes: 5 de 5, 100% de acerto, medindo só 10% da base. Com um filtro que deixa poucos, a busca exata entre eles ganha dos índices.", "After: 0.7 of 5 come back, on average. During: 69% of the neighbours. Before: 5 of 5, 100% recall, measuring just 10% of the base. With a filter that leaves few, exact search among them beats the indexes."),
        [L("Rode os três e compare quantos resultados voltam.", "Run all three and compare how many results come back."), L("Um deles mede todo mundo que vale, e só eles.", "One of them measures everyone who qualifies, and only them.")],
        metas=[meta(L("Voltarem 5 de 5", "5 of 5 returned"), "voltam", ">=", 5, L("O filtro cortou depois da busca, e sobrou pouco.", "The filter cut after the search, and little was left.")), meta(L("Acerto de 95% ou mais", "Recall of 95% or more"), "acerto", ">=", .95, L("O índice abriu regiões onde há poucos textos de testes. Outro momento resolve.", "The index opened regions with few testing texts. Another moment solves it."))],
        cobrir={"modo": ["depois", "junto", "antes"]}, cobrirTx=L("Rodar os três momentos", "Run all three moments"), fixos={"assunto": "gecko-test", "cand": 10},
        prever=prever(L("buscando 10 e filtrando depois, quantos dos 5 voltam, em média?", "fetching 10 and filtering after, how many of the 5 come back, on average?"), [L("os 5", "all 5"), L("uns 3", "about 3"), L("menos de 1", "fewer than 1")], 2, L("Se 1 em cada 10 textos é de testes, em 10 buscados cabe mais ou menos 1.", "If 1 text in 10 is about testing, 10 fetched hold roughly 1."))),
     escolha(L("Esta consulta usa um índice HNSW e devolveu só 2 linhas, embora existam milhares de textos de 2026. Por quê?", "This query uses an HNSW index and returned only 2 rows, though there are thousands of texts from 2026. Why?"),
        [(L("Porque o filtro foi aplicado aos 40 que o índice trouxe", "Because the filter was applied to the 40 the index returned"), True, L("Com índice aproximado, o `WHERE` age depois. Se 5% são de 2026, dos 40 sobram uns 2.", "With an approximate index, the `WHERE` acts afterwards. If 5% are from 2026, about 2 of the 40 are left.")),
         (L("Porque o `LIMIT` é lido antes do `WHERE` no SQL", "Because `LIMIT` is read before `WHERE` in SQL"), False, L("O `LIMIT` é o último a agir.", "`LIMIT` is the last to act.")),
         (L("Porque só 2 textos de 2026 são parecidos com a pergunta", "Because only 2 texts from 2026 are similar to the question"), False, L("Busca vetorial sempre completa a lista com os menos distantes, se puder.", "Vector search always fills the list with the least distant, if it can."))],
        L("Saídas no pgvector: ligar a busca iterativa (`SET hnsw.iterative_scan = strict_order;`), que continua procurando até encher ou chegar a um limite; criar um índice comum na coluna do filtro, para casos bem seletivos; ou um índice parcial por valor, se forem poucos valores.", "Ways out in pgvector: turn on iterative scanning (`SET hnsw.iterative_scan = strict_order;`), which keeps looking until it fills up or reaches a limit; an ordinary index on the filter column, for very selective cases; or a partial index per value, when there are few values."),
        [L("Quantos textos o índice entrega para o filtro? Lembre do ef.", "How many texts does the index hand to the filter? Remember ef."), L("40 × a parte que é de 2026.", "40 × the share from 2026.")],
        codigo("busca.sql", """
SELECT id, texto
FROM glossario
WHERE criado >= '2026-01-01'
ORDER BY embedding <=> $1
LIMIT 5;
"""))],
    escolha(L("Cada empresa só pode ver os próprios documentos. O programa busca os 20 mais próximos de **todas** e esconde na tela os que não são dela. O que está errado?", "Each company may only see its own documents. The program fetches the 20 nearest from **all** of them and hides on screen the ones that aren't its own. What's wrong?"),
        [(L("Só o desempenho: bastaria buscar 200 em vez de 20", "Only performance: fetching 200 instead of 20 would do"), False, L("Buscar mais traz ainda mais documentos dos outros.", "Fetching more brings even more of other people's documents.")),
         (L("Nada, se a tela esconder antes de a pessoa enxergar", "Nothing, as long as the screen hides them in time"), False, L("O dado já saiu do banco e chegou ao navegador.", "The data has already left the database and reached the browser.")),
         (L("Documentos alheios saem do banco: é vazamento", "Other companies' documents leave the database: a leak"), True, L("O filtro de dono vai na consulta, de preferência garantido pelo próprio banco.", "The owner filter goes in the query, ideally enforced by the database itself."))],
        L("Permissão não é enfeite de tela. No PostgreSQL, a segurança por linha (RLS) faz o banco esconder as linhas que a pessoa não pode ver, mesmo se o programa esquecer o filtro.", "Permission isn't screen decoration. In PostgreSQL, row-level security (RLS) makes the database hide the rows someone may not see, even if the program forgets the filter."),
        [L("Até onde o documento viajou antes de ser escondido?", "How far did the document travel before being hidden?"), L("Quem abrir as ferramentas do navegador vê o quê?", "What would someone see in the browser's tools?")]),
    L("Filtro seletivo: filtre antes e meça todos. Permissão: sempre na consulta.", "Selective filter: filter first and measure them all. Permission: always in the query."),
    [escolha(L("O filtro deixa 300 textos de uma base de 2 milhões. Qual é o caminho mais seguro?", "The filter leaves 300 texts out of 2 million. What's the safest route?"),
        [(L("Medir os 300 com busca exata", "Measure the 300 with exact search"), True, L("300 distâncias são quase de graça, e nenhuma vizinha se perde.", "300 distances are almost free, and no neighbour is missed.")),
         (L("Buscar 300 no índice e filtrar depois", "Fetch 300 from the index and filter after"), False, L("Provavelmente nenhum dos 300 valeria.", "Probably none of those 300 would qualify.")),
         (L("Criar um índice novo a cada pergunta", "Create a new index for each question"), False, L("Criar o índice custa muito mais que medir 300.", "Building the index costs far more than measuring 300."))],
        L("Com poucos candidatos, a exata é imbatível.", "With few candidates, exact search is unbeatable."),
        [L("Quanto tempo leva medir 300 vetores?", "How long does measuring 300 vectors take?"), L("Menos de um milissegundo.", "Under a millisecond.")])]))

M.append(missao("m11b", L("Chegou um bando novo", "A new flock has arrived"), "starling",
    L("No outono chegaram as aves de outra região: textos sobre energia elétrica e sobre preços de padaria. As regiões do nosso papel foram desenhadas **antes** delas. Eu continuo achando os antigos. E os novos?",
      "In autumn, birds arrived from another region: texts on electric power and on bakery pricing. Our paper's regions were drawn **before** them. I still find the old ones. What about the new?"),
    L("Um banco vetorial vive mudando. Três cuidados:\n- **Entrou ou mudou um texto:** gere o vetor de novo. Vetor velho com texto novo é mentira silenciosa.\n- **Saiu um texto:** apague o vetor junto. Senão ele continua aparecendo na busca.\n- **Mudou o tipo de texto:** centros e PCA foram aprendidos com a base antiga. O acerto cai justamente nos assuntos novos, e a média geral esconde.\nPor isso, meça o acerto **por assunto**, e refaça o índice quando algum cair.",
      "A vector database keeps changing. Three things to look after:\n- **A text came in or changed:** make its vector again. An old vector with a new text is a silent lie.\n- **A text left:** delete its vector too. Otherwise it keeps showing up in searches.\n- **The kind of text changed:** centres and PCA were learned from the old base. Recall falls on the new subjects in particular, and the overall average hides it.\nSo measure recall **by subject**, and rebuild the index when one of them drops."),
    [termo(L("Desvio (drift)", "Drift"), L("Quando os dados de hoje já não se parecem com os que serviram para montar o sistema.", "When today's data no longer resembles the data the system was built on.")),
     termo(L("Impressão digital (hash)", "Fingerprint (hash)"), L("Um código curto calculado do texto. Se o texto muda, o código muda, e dá para saber que o vetor envelheceu.", "A short code computed from the text. If the text changes, the code changes, so you know the vector is stale."))],
    [python(L("Descubra o que fazer em cada sincronização: quais textos precisam de vetor novo e quais vetores precisam sair", "Work out what each sync has to do: which texts need a new vector and which vectors must go"), "atualizar.py", """
def atualizar(textos, guardados, modelo):
    «# textos: {id: texto}   guardados: {id: (texto, modelo)} do dia em que o vetor foi feito|# texts: {id: text}   stored: {id: (text, model)} from the day the vector was made»
    novos = [i for i in textos if i not in guardados]
    remover = []
    return novos, remover
""", [caso(L("Texto que entrou", "A text that came in"), "def test_novo():\n    assert atualizar({1: 'a', 2: 'b'}, {1: ('a', 'm1')}, 'm1') == ([2], [])"),
      caso(L("Texto que mudou precisa de vetor novo", "A changed text needs a new vector"), "def test_mudou():\n    assert atualizar({1: 'x'}, {1: ('a', 'm1')}, 'm1') == ([1], [])", porque=L("O id 1 já está guardado, mas com outro texto. Compare o par (texto, modelo) inteiro.", "Id 1 is stored, but with another text. Compare the whole (text, model) pair.")),
      caso(L("Trocou o modelo: refazer", "The model changed: redo"), "def test_modelo():\n    assert atualizar({1: 'a', 2: 'b'}, {1: ('a', 'm1'), 2: ('b', 'm2')}, 'm2') == ([1], [])"),
      caso(L("Texto que saiu: apagar o vetor", "A text that left: delete the vector"), "def test_some():\n    assert atualizar({1: 'a'}, {1: ('a', 'm1'), 9: ('z', 'm1')}, 'm1') == ([], [9])")],
     """
def atualizar(textos, guardados, modelo):
    novos = [i for i in textos if guardados.get(i) != (textos[i], modelo)]
    remover = [i for i in guardados if i not in textos]
    return novos, remover
""", L("Uma comparação resolve entrada, mudança e troca de modelo. Em bases grandes se guarda a impressão digital do texto em vez do texto inteiro.", "One comparison handles arrivals, changes and a new model. On large bases you store the text's fingerprint instead of the whole text."),
     [L("`guardados.get(i)` devolve o par (texto, modelo) ou `None`.", "`stored.get(i)` returns the (text, model) pair, or `None`."), L("Precisa de vetor novo quando `guardados.get(i) != (textos[i], modelo)`. E saem os ids que não estão mais em `textos`.", "It needs a new vector when `stored.get(i) != (texts[i], model)`. And out go the ids no longer in `texts`.")]),
     bancada(L("As regiões foram desenhadas antes dos assuntos novos. Recupere 95% de acerto nos **novos** medindo no máximo 30% da base", "The regions were drawn before the new subjects. Get recall on the **new** ones back to 95% while measuring at most 30% of the base"), "estacoes",
        [param("mapa", L("Regiões desenhadas", "Regions drawn"), [op("antigo", "Antes dos textos novos", "Before the new texts"), op("novo", "De novo, com todos", "Again, with all of them")], ini="antigo"), param("visitas", L("Regiões abertas", "Regions opened"), [op(x, str(x)) for x in (1, 2, 4, 8)], ini=4)], ["antigas", "novas", "trabalho"],
        [{"mapa": "antigo", "visitas": 4}, {"mapa": "antigo", "visitas": 8}, {"mapa": "novo", "visitas": 4}],
        L("Com o desenho antigo e 4 regiões: 82% nos antigos e 65% nos novos. Abrir 8 leva os novos a 90%, com quase o dobro do trabalho. Redesenhar resolve: 98% nos novos com o mesmo esforço de antes.\nO HNSW não tem centros e recebe textos novos ligando cada um aos vizinhos. Sofre menos com isso, mas muitas remoções também pedem refazer. Meça do mesmo jeito.", "With the old drawing and 4 regions: 82% on the old and 65% on the new. Opening 8 takes the new to 90%, for almost twice the work. Redrawing solves it: 98% on the new for the same effort as before.\nHNSW has no centres and takes in new texts by linking each to its neighbours. It suffers less from this, but many deletions also call for a rebuild. Measure it the same way."),
        [L("Abrir mais regiões ajuda, mas estoura o trabalho.", "Opening more regions helps, but blows the work limit."), L("E se as regiões conhecessem os textos novos?", "What if the regions knew about the new texts?")],
        metas=[meta(L("95% ou mais nos assuntos novos", "95% or more on the new subjects"), "novas", ">=", .95, L("Os textos novos caíram em regiões feitas para outros assuntos.", "The new texts fell into regions made for other subjects.")), meta(L("No máximo 30% da base medida", "At most 30% of the base measured"), "trabalho", "<=", .3, L("Trabalho demais: a saída não é abrir mais.", "Too much work: opening more isn't the way out."))],
        cobrir={"mapa": ["antigo", "novo"]}, cobrirTx=L("Rodar com o desenho antigo e com o novo", "Run with the old drawing and the new one"),
        contexto=nota(L("São 494 textos antigos e 130 novos, com 22 perguntas sobre os antigos e 8 sobre os novos. Com tão poucas perguntas, o número serve para comparar, não para prometer.", "There are 494 old texts and 130 new ones, with 22 questions on the old and 8 on the new. With so few questions, the figures are for comparing, not promising."))) ],
    escolha(L("O painel mostra “acerto médio: 91%”, estável há meses. Um cliente que só usa o assunto novo reclama que não acha nada. O que você pede?", "The dashboard shows “average recall: 91%”, steady for months. A customer who only uses the new subject complains they can't find anything. What do you ask for?"),
        [(L("Que o cliente reformule as perguntas dele", "That the customer rephrase their questions"), False, L("Pode ajudar uma vez. O defeito continua para todos os outros.", "It may help once. The fault remains for everyone else.")),
         (L("Uma média com mais casas decimais e mais perguntas", "An average with more decimals and more questions"), False, L("Se quase todas forem do assunto antigo, a média continua escondendo.", "If nearly all are on the old subject, the average still hides it.")),
         (L("O acerto e o número de perguntas por assunto", "Recall and number of questions by subject"), True, L("O assunto novo é pequeno e some na média.", "The new subject is small and vanishes in the average."))],
        L("Média boa pode conviver com um grupo mal atendido. Separe por assunto, idioma e cliente antes de dizer que está tudo bem.", "A good average can sit alongside a badly served group. Split by subject, language and customer before saying all is well."),
        [L("Quem pesa pouco na média?", "Who weighs little in the average?"), L("Separe os números antes de juntar.", "Split the numbers before pooling them.")]),
    L("Texto mudou, vetor muda. Texto saiu, vetor sai. E o acerto se mede por assunto, sempre.", "Text changes, vector changes. Text leaves, vector leaves. And recall is measured by subject, always."),
    [escolha(L("Um documento foi apagado da tabela de textos, mas o vetor dele ficou. O que acontece?", "A document was deleted from the texts table, but its vector stayed. What happens?"),
        [(L("O banco percebe e ignora esse vetor nas buscas", "The database notices and ignores that vector in searches"), False, L("Ele não sabe que o texto saiu, se ninguém contou.", "It doesn't know the text left unless told.")),
         (L("Ele continua ocupando lugar entre os resultados", "It keeps taking a place among the results"), True, L("Pode até mostrar algo que devia ter sumido, inclusive dado pessoal.", "It may even show something that should be gone, personal data included.")),
         (L("Todas as distâncias passam a sair erradas", "Every distance starts coming out wrong"), False, L("As outras não mudam.", "The others don't change."))],
        L("Guardar vetor e texto na mesma linha, no mesmo banco, evita esse desencontro.", "Keeping vector and text in the same row, in the same database, avoids the mismatch."),
        [L("Quem avisa a busca que o texto saiu?", "Who tells the search the text is gone?"), L("O vetor ainda está lá, perto de alguma pergunta.", "The vector is still there, near some question.")])]))

M.append(missao("m11c", L("Rápida, certa e inútil", "Fast, correct and useless"), "tico",
    L("Acerto de **99%**! Resposta em 3 milissegundos! E as pessoas dizem que a busca é ruim. Elas não leram o meu relatório?",
      "**99%** recall! Answers in 3 milliseconds! And people say the search is bad. Haven't they read my report?"),
    L("São duas provas diferentes:\n- **O índice acertou?** Compara com a busca exata. É o acerto (recall) deste curso até aqui.\n- **O resultado serviu?** Compara com o que uma **pessoa** marcou como resposta boa. É a relevância.\nUm índice perfeito sobre um modelo ruim devolve, com perfeição, os textos errados.\nPara medir a relevância: junte perguntas reais, peça a pessoas que marquem os textos úteis e calcule, por exemplo, quantos dos 5 primeiros servem (**precisão nos 5**). Se cada pergunta tem uma só resposta certa, conte em quantas perguntas ela aparece entre as 5 primeiras.\nCuidado com a palavra: em outros textos, recall quer dizer “dos textos úteis, quantos vieram”, e não “comparado com a busca exata”.",
      "These are two different exams:\n- **Did the index get it right?** Compare with exact search. That's the recall used in this course so far.\n- **Was the result useful?** Compare with what a **person** marked as a good answer. That's relevance.\nA perfect index on a poor model returns, perfectly, the wrong texts.\nTo measure relevance: gather real questions, have people mark the useful texts, and work out, say, how many of the first 5 are useful (**precision at 5**). If each question has a single right answer, count how many questions have it in the first 5.\nMind the word: elsewhere, recall means “of the useful texts, how many came back”, not “compared with exact search”."),
    [termo(L("Relevância", "Relevance"), L("O quanto um resultado serve a quem perguntou. Quem julga é gente.", "How useful a result is to whoever asked. People are the judges.")),
     termo(L("Precisão em k", "Precision at k"), L("Dos k primeiros resultados, que parte é relevante.", "Of the first k results, what share is relevant."))],
    [python(L("Calcule a precisão nos `k` primeiros: que parte deles foi marcada como relevante", "Work out precision in the first `k`: what share of them was marked relevant"), "precisao.py", """
def precisao(ranking, valem, k):
    «# ranking: ids na ordem da busca   valem: ids marcados por pessoas|# ranking: ids in search order   relevant: ids marked by people»
    certos = [i for i in ranking if i in valem]
    return len(certos) / k
""", [caso(L("Dois dos cinco primeiros servem: 0,4", "Two of the first five are useful: 0.4"), "def test_dois():\n    assert precisao([7, 3, 9, 1, 5], {3, 5}, 5) == 0.4"),
      caso(L("Não conta quem aparece depois do k", "Doesn't count anyone after k"), "def test_corta():\n    assert precisao([7, 3, 9, 1, 5], {3, 5}, 2) == 0.5", porque=L("Com k = 2, só importam 7 e 3. O 5 está lá embaixo.", "With k = 2, only 7 and 3 matter. The 5 is further down.")),
      caso(L("Nenhum serve: zero", "None is useful: zero"), "def test_zero():\n    assert precisao([7, 3, 9], {4}, 3) == 0")],
     """
def precisao(ranking, valem, k):
    certos = [i for i in ranking[:k] if i in valem]
    return len(certos) / k
""", L("Repare que nem a distância nem o índice aparecem aqui. Só a lista e a opinião de quem usa.", "Notice that neither distance nor index appears here. Just the list and the users' judgement."),
     [L("A lista precisa ser cortada antes de contar.", "The list has to be cut before counting."), "`ranking[:k]`"]),
     classificar(L("A busca foi mal. O que cada achado manda investigar?", "The search did badly. What does each finding tell you to investigate?"),
        [("i", L("O índice", "The index")), ("m", L("O modelo ou os trechos", "The model or the chunks")), ("d", L("O acervo", "The collection"))],
        [(L("A busca exata traz o texto certo, e a aproximada não", "Exact search returns the right text, approximate doesn't"), "i"), (L("Nem a busca exata traz o texto certo, que está na base", "Not even exact search returns the right text, which is in the base"), "m"), (L("Ninguém nunca escreveu um texto que responda à pergunta", "Nobody ever wrote a text that answers the question"), "d"), (L("Subir o ef faz o texto certo aparecer", "Raising ef makes the right text appear"), "i"), (L("O trecho certo está misturado com outros três assuntos", "The right chunk is mixed with three other subjects"), "m")],
        L("Primeiro a busca exata, para tirar o índice da história. Depois, a pergunta mais simples de todas: a resposta existe na base?", "Exact search first, to take the index out of the story. Then the simplest question of all: is the answer in the base?"),
        [L("Se medir tudo resolve, era o atalho.", "If measuring everything fixes it, it was the shortcut."), L("Se medir tudo não resolve e o texto existe, é a representação dele.", "If measuring everything doesn't fix it and the text exists, it's how it's represented.")])],
    multipla(L("A busca vai incluir mensagens de clientes. O que precisa entrar no plano?", "The search will include customer messages. What has to be in the plan?"),
        [(L("Tratar os vetores como dado pessoal, porque dá para recuperar parte do texto a partir deles", "Treat the vectors as personal data, since part of the text can be recovered from them"), True), (L("Apagar o vetor quando a pessoa pedir a exclusão da mensagem", "Delete the vector when the person asks for the message to be erased"), True), (L("Publicar os vetores abertamente, já que são só números", "Publish the vectors openly, since they're just numbers"), False), (L("Saber para onde o texto vai, se o modelo roda em outra empresa", "Know where the text goes, if the model runs at another company"), True), (L("Guardar menos: só as mensagens que a busca precisa", "Store less: only the messages the search needs"), True)],
        L("Vetor não é anonimização. Pesquisas já reconstruíram boa parte de textos curtos a partir dos embeddings. Quem protege o texto protege o vetor do mesmo jeito.", "A vector isn't anonymisation. Research has already rebuilt much of short texts from their embeddings. Protect the vector the same way you protect the text."),
        [L("Quatro das cinco são cuidados. Uma é um vazamento.", "Four of the five are precautions. One is a leak."), L("“Só números” que guardam o sentido do texto.", "“Just numbers” that hold the text's meaning.")]),
    L("Acerto do índice e relevância são provas diferentes. A segunda só se faz com perguntas reais e gente julgando.", "Index recall and relevance are different exams. The second needs real questions and people judging."),
    [escolha(L("O índice tem 99% de acerto e as pessoas não acham o que querem. Qual é a leitura certa?", "The index has 99% recall and people can't find what they want. What's the right reading?"),
        [(L("O índice está bem: o defeito vem antes", "The index is fine: the fault comes earlier"), True, L("Modelo, trechos, idioma ou acervo.", "Model, chunks, language or collection.")),
         (L("Falta 1%: com 100% de acerto, elas vão achar", "1% is missing: at 100% recall they'll find it"), False, L("Esse 1% traria outros textos parecidos para o mesmo modelo.", "That 1% would bring other texts that look alike to the same model.")),
         (L("As pessoas estão perguntando do jeito errado", "People are asking the wrong way"), False, L("As perguntas reais são o que o sistema precisa atender.", "Real questions are what the system has to serve."))],
        L("99% de acerto diz: “devolvi o que a busca exata devolveria”. Nada mais.", "99% recall says: “I returned what exact search would have”. Nothing more."),
        [L("Acerto comparado com quê?", "Recall compared with what?"), L("Com a busca exata, não com a opinião de quem usa.", "With exact search, not with the user's judgement.")])], desafio=True))

# ================= 12 Revoada =================
M.append(missao("m12a", L("Precisa mesmo de um banco vetorial?", "Do you really need a vector database?"), "garca",
    L("Vieram me pedir um pincel enorme, importado, para escrever um bilhete. Eu dei um lápis. Nem todo bilhete pede sumi-ê, e nem toda busca pede um banco vetorial. Escolher o menor instrumento que resolve também é arte.",
      "They came asking for a huge imported brush to write a note. I gave them a pencil. Not every note calls for sumi-ê, and not every search calls for a vector database. Choosing the smallest tool that does the job is an art too."),
    L("Do mais simples ao mais pesado:\n- **Busca comum:** a pessoa sabe o nome, o código ou a palavra. Rápida, exata, explicável.\n- **NumPy ou arquivo:** alguns milhares de vetores que mudam pouco. As quatro linhas da primeira parte.\n- **O banco que você já tem, com vetores:** pgvector no PostgreSQL. Texto, filtro, permissão e vetor na mesma linha, com transações e cópia de segurança.\n- **Banco vetorial dedicado:** muitas dezenas de milhões de vetores, muita busca ao mesmo tempo, ou recursos que o seu banco não tem. É mais um sistema para manter em dia com o principal.\nMuita gente chega aqui por causa do **RAG**: buscar trechos e entregá-los a um modelo de linguagem para ele responder. A busca é esta mesma. Se ela traz o trecho errado, a resposta sai errada e bem escrita.",
      "From simplest to heaviest:\n- **Ordinary search:** the person knows the name, code or word. Fast, exact, explainable.\n- **NumPy or a file:** a few thousand vectors that rarely change. The four lines from part one.\n- **The database you already have, with vectors:** pgvector on PostgreSQL. Text, filter, permission and vector in one row, with transactions and backups.\n- **A dedicated vector database:** many tens of millions of vectors, many searches at once, or features your database lacks. It's one more system to keep in sync with the main one.\nMany people get here because of **RAG**: fetching chunks and handing them to a language model to answer from. The search is this same one. If it brings the wrong chunk, the answer comes out wrong and well written."),
    [termo("PostgreSQL", L("Banco de dados aberto e muito usado, que guarda tabelas e aceita extensões como o pgvector.", "A widely used open database that stores tables and accepts extensions such as pgvector.")),
     termo(L("Banco dedicado", "Dedicated database"), L("Sistema feito só para vetores. Há vários abertos, como Milvus, Qdrant e Weaviate.", "A system built just for vectors. Several are open, such as Milvus, Qdrant and Weaviate."))],
    [classificar(L("Qual é o menor instrumento que resolve cada caso?", "What's the smallest tool that does each job?"),
        [("c", L("Busca comum", "Ordinary search")), ("n", "NumPy"), ("p", L("O banco que já existe + vetores", "Existing database + vectors")), ("v", L("Banco dedicado", "Dedicated database"))],
        [(L("Achar a nota fiscal pelo número", "Find an invoice by its number"), "c"), (L("Um caderno de estudo com 800 definições", "A study notebook with 800 definitions"), "n"), (L("Loja com PostgreSQL, 200 mil produtos, filtro por estoque e preço", "Shop on PostgreSQL, 200 thousand products, filtered by stock and price"), "p"), (L("Site de imagens: 2 bilhões de fotos, milhares de buscas por segundo", "Image site: 2 billion photos, thousands of searches a second"), "v"), (L("Listar os clientes que moram em Recife", "List customers who live in Recife"), "c")],
        L("O caso do meio é o mais comum na vida real. Manter tudo no mesmo banco evita o texto e o vetor saírem de sincronia.", "The middle case is the most common in real life. Keeping everything in one database stops text and vector drifting apart."),
        [L("Primeiro separe os que têm resposta exata.", "First set aside those with an exact answer."), L("Depois olhe o tamanho, e o que a equipe já tem.", "Then look at size, and what the team already has.")]),
     escolha(L("Uma equipe pequena já usa PostgreSQL, tem 300 mil textos e quer busca por sentido. Um vendedor oferece um banco dedicado “dez vezes mais rápido”. O que pedir antes de decidir?", "A small team already uses PostgreSQL, has 300 thousand texts and wants search by meaning. A salesperson offers a dedicated database “ten times faster”. What should they ask for first?"),
        [(L("O nome das empresas grandes que já usam o produto", "The names of big companies already using it"), False, L("O problema delas pode ser mil vezes maior que o seu.", "Their problem may be a thousand times bigger than yours.")),
         (L("Um teste com os textos, os filtros e o acerto de vocês", "A test with your own texts, filters and recall"), True, L("Dez vezes mais rápido com que acerto, com que filtro, com que memória?", "Ten times faster at what recall, with which filter, using how much memory?")),
         (L("Um desconto, porque mais rápido é sempre melhor", "A discount, because faster is always better"), False, L("Se hoje leva 20 milissegundos, ninguém vai notar 2.", "If it takes 20 milliseconds today, nobody will notice 2."))],
        L("Velocidade sem o acerto ao lado não diz nada. E entra na conta o trabalho de manter dois sistemas de acordo.", "Speed without recall next to it says nothing. And the work of keeping two systems in agreement is part of the price."),
        [L("Mais rápido em que condições?", "Faster under what conditions?"), L("Teste com os seus dados.", "Test with your data.")])],
    escolha(L("As pessoas digitam no site o código exato da peça, como “RX-4471”. A busca vetorial traz peças “parecidas” e às vezes erra o código. O que fazer?", "People type the exact part code on the site, such as “RX-4471”. Vector search returns “similar” parts and sometimes misses the code. What do you do?"),
        [(L("Treinar um modelo de embeddings com todos os códigos", "Train an embedding model on all of the shop's codes"), False, L("Caro, e ainda aproximado. O código tem resposta exata.", "Expensive, and still approximate. A code has an exact answer.")),
         (L("Subir o ef até o código aparecer em primeiro lugar", "Raise ef until the code comes first"), False, L("O índice já traz os mais próximos. Para o modelo, RX-4471 e RX-4417 são quase iguais.", "The index already returns the nearest. To the model, RX-4471 and RX-4417 are nearly the same.")),
         (L("Procurar o código exato antes, e o sentido depois", "Look up the exact code first, meaning second"), True, L("Cada pergunta com o instrumento dela.", "Each question with its own tool."))],
        L("Códigos, nomes próprios e siglas são o ponto fraco dos embeddings e o ponto forte da busca comum. Juntar as duas é a próxima missão.", "Codes, proper names and acronyms are embeddings' weak spot and ordinary search's strength. Joining the two is the next mission."),
        [L("Existe uma resposta exata para “RX-4471”?", "Is there an exact answer to “RX-4471”?"), L("Quem é bom em igualdade?", "Which tool is good at equality?")]),
    L("Comece pelo menor instrumento que resolve. Só cresça quando uma medida, e não uma moda, pedir.", "Start with the smallest tool that does the job. Grow only when a measurement asks for it, not a trend."),
    [escolha(L("Qual é uma boa razão para guardar os vetores no banco que já existe?", "What's a good reason to keep vectors in the database you already have?"),
        [(L("Texto, filtro e vetor mudam juntos", "Text, filter and vector change together"), True, L("Uma transação só, uma cópia de segurança só.", "One transaction, one backup.")),
         (L("Ele sempre é mais rápido que um banco só de vetores", "It's always faster than a vector-only database"), False, L("Em bases enormes, costuma ser o contrário.", "On huge bases, it's usually the other way round.")),
         (L("Ele dispensa escolher um modelo de embeddings", "It removes the need to choose an embedding model"), False, L("O modelo continua necessário em qualquer banco.", "You need the model with any database."))],
        L("Menos sistemas, menos desencontro.", "Fewer systems, fewer mismatches."),
        [L("Lembre do vetor que ficou depois de o texto sair.", "Remember the vector that stayed after its text left."), L("Na mesma linha, isso não acontece.", "In the same row, that can't happen.")])]))

M.append(missao("m12b", L("Duas listas, um bando", "Two lists, one flock"), "starling",
    L("A busca por palavra acha “RX-4471” de primeira e não entende “peça que faz barulho”. A busca vetorial entende o barulho e tropeça no código. Por que escolher? Nós voamos juntos!",
      "Word search finds “RX-4471” right away and doesn't get “part that makes a noise”. Vector search gets the noise and trips on the code. Why choose? We fly together!"),
    L("**Busca híbrida** roda as duas e junta as listas. O problema: as notas não se comparam. Uma vai de 0 a 2, a outra pode passar de 30.\nA saída mais usada ignora as notas e usa só o **lugar** na lista. Chama-se RRF (fusão por posição recíproca):\n- cada texto ganha **1 ÷ (60 + lugar)** em cada lista em que aparece;\n- somam-se os pontos;\n- ordena-se do maior para o menor.\nQuem vai bem nas duas sobe. O 60 é um costume, que evita que o primeiro lugar valha demais.",
      "**Hybrid search** runs both and merges the lists. The trouble: the scores don't compare. One runs from 0 to 2, the other can go over 30.\nThe most common way out ignores scores and uses only the **rank** on each list. It's called RRF (reciprocal rank fusion):\n- each text earns **1 ÷ (60 + rank)** on each list it appears on;\n- the points are added;\n- sort from highest to lowest.\nWhoever does well on both rises. The 60 is a convention that keeps first place from counting too much."),
    [termo(L("Busca híbrida", "Hybrid search"), L("Juntar a busca por palavra com a busca vetorial.", "Combining word search with vector search.")),
     termo("RRF", L("Reciprocal rank fusion: juntar listas somando 1 ÷ (60 + lugar).", "Reciprocal rank fusion: merging lists by adding 1 ÷ (60 + rank).")),
     termo("BM25", L("A nota clássica da busca por palavra: vale mais a palavra rara que se repete em um texto curto. O PostgreSQL já traz busca por palavra (`tsvector` e `tsquery`), mas a nota dela não é BM25, que pede extensão.", "The classic word-search score: a rare word repeated in a short text is worth more. PostgreSQL has word search built in (`tsvector` and `tsquery`), but its score isn't BM25, which needs an extension."))],
    [python(L("Junte várias listas com RRF. O primeiro lugar é o lugar 1", "Merge several lists with RRF. First place is rank 1"), "fundir.py", """
def fundir(listas, c=60):
    notas = {}
    for lista in listas:
        for posicao, item in enumerate(lista, start=1):
            notas[item] = 1 / (c + posicao)
    return sorted(notas, key=lambda item: -notas[item])
""", [caso(L("Quem aparece nas duas listas sobe", "Whoever is on both lists rises"), "def test_soma():\n    assert fundir([['a', 'b', 'c'], ['d', 'b', 'e']])[0] == 'b'", porque=L("O segundo valor de “b” está apagando o primeiro. Some.", "The second value for “b” is erasing the first. Add them.")),
      caso(L("Uma lista só mantém a ordem", "A single list keeps its order"), "def test_uma():\n    assert fundir([['x', 'y', 'z']]) == ['x', 'y', 'z']"),
      caso(L("Ninguém se perde", "Nobody gets lost"), "def test_todos():\n    assert sorted(fundir([['a', 'b'], ['c'], ['b', 'd']])) == ['a', 'b', 'c', 'd']")],
     """
def fundir(listas, c=60):
    notas = {}
    for lista in listas:
        for posicao, item in enumerate(lista, start=1):
            notas[item] = notas.get(item, 0) + 1 / (c + posicao)
    return sorted(notas, key=lambda item: -notas[item])
""", L("Com 60, o segundo lugar em duas listas (2 ÷ 62) vale quase o dobro do primeiro lugar em uma só (1 ÷ 61).", "With 60, second place on two lists (2 ÷ 62) is worth almost twice first place on just one (1 ÷ 61)."),
     [L("Um item pode aparecer em mais de uma lista. O que acontece com os pontos dele?", "An item may appear on more than one list. What happens to its points?"), L("Use `notas.get(item, 0) + 1 / (c + posicao)`.", "Use `scores.get(item, 0) + 1 / (c + rank)`.")]),
     classificar(L("Para cada pergunta, qual das duas buscas deve ir melhor sozinha?", "For each question, which search should do better on its own?"),
        [("p", L("Por palavra", "By word")), ("v", L("Vetorial", "Vector"))],
        [(L("“erro E-1042”", "“error E-1042”"), "p"), (L("“meu programa fica lento depois do almoço”", "“my program gets slow after lunch”"), "v"), (L("“contrato 88/2026 Souza”", "“contract 88/2026 Souza”"), "p"), (L("“como peço para desfazer uma compra”", "“how do I ask to undo a purchase”"), "v"), (L("“algo parecido com este parágrafo”", "“something like this paragraph”"), "v")],
        L("Código, número e nome próprio: palavra. Situação descrita com outras palavras: vetor. Como ninguém avisa qual tipo vai digitar, rode as duas.", "Codes, numbers and proper names: words. A situation described in other words: vectors. Since nobody says which kind they'll type, run both."),
        [L("Há um termo que precisa aparecer escrito igual?", "Is there a term that has to appear exactly as written?"), L("Se a resposta pode usar outras palavras, é vetorial.", "If the answer may use other words, it's vector.")])],
    escolha(L("Um colega junta as listas somando a distância de cosseno com a nota BM25. Os resultados ficaram estranhos. Por quê?", "A colleague merges the lists by adding cosine distance to the BM25 score. The results are odd. Why?"),
        [(L("As escalas diferem, e numa delas menos é melhor", "The scales differ, and on one, less is better"), True, L("Distância 0,2 é ótima; BM25 0,2 é péssimo. Somar mistura elogio com crítica.", "Distance 0.2 is great; BM25 0.2 is awful. Adding them mixes praise with criticism.")),
         (L("O BM25 só funciona em textos escritos em inglês", "BM25 only works on texts written in English"), False, L("Funciona em qualquer idioma com palavras separadas.", "It works in any language with separate words.")),
         (L("Era preciso multiplicar as duas notas, não somar", "The two scores should be multiplied, not added"), False, L("Continuaria misturando sentidos opostos.", "It would still mix opposite meanings."))],
        L("O RRF escapa disso porque só olha o lugar na fila. Dá para juntar notas também, mas é preciso pôr na mesma escala e escolher pesos com teste.", "RRF avoids this because it only looks at the place in line. You can merge scores too, but you have to put them on one scale and choose weights by testing."),
        [L("Uma distância boa é grande ou pequena? E uma nota boa?", "Is a good distance large or small? And a good score?"), L("Elas apontam para lados opostos.", "They point in opposite directions.")]),
    L("Palavra acha o nome, vetor acha o sentido. Junte pelo lugar na lista, não pela nota.", "Words find the name, vectors find the meaning. Merge by rank, not by score."),
    [escolha(L("No RRF com 60, quanto vale um segundo lugar em uma lista?", "In RRF with 60, how much is second place on one list worth?"),
        [("1 ÷ 62", True, L("60 mais o lugar, 2.", "60 plus the rank, 2.")), ("1 ÷ 2", False, L("Faltou somar o 60.", "The 60 is missing.")), ("60 ÷ 2", False, L("O 60 entra somado, embaixo.", "The 60 is added, underneath."))],
        L("Um dividido por (60 + lugar).", "One divided by (60 + rank)."),
        [L("O lugar é 2.", "The rank is 2."), "60 + 2"])]))

M.append(missao("m12c", L("Do caderno ao banco", "From notebook to database"), "garca",
    L("Já sabe medir, encurtar, saltar e conferir. Falta o último traço, o mais discreto: deixar funcionando para os outros, com o nome de quem fez e o que ficou por saber. É esse traço que separa um rascunho de uma obra.",
      "You can measure, shorten, hop and check. The last stroke remains, the quietest: leave it working for others, with the maker's name and what's still unknown. That stroke is what separates a sketch from a work."),
    L("O que uma busca vetorial precisa ter ao ser entregue:\n- **de onde vieram** os textos, com licença;\n- **modelo e versão**, medida, tamanho do trecho e idioma;\n- **índice e botões** (M, ef, lists, probes), com o motivo;\n- **acerto** contra a busca exata e **relevância** julgada por pessoas, por assunto;\n- **como atualizar**, apagar e voltar atrás;\n- **limites:** o que não foi testado.",
      "What a vector search needs when it's delivered:\n- **where** the texts came from, with their licence;\n- **model and version**, measure, chunk size and language;\n- **index and dials** (M, ef, lists, probes), with the reasons;\n- **recall** against exact search and **relevance** judged by people, by subject;\n- **how to update**, delete and roll back;\n- **limits:** what wasn't tested."),
    [termo(L("Chave primária", "Primary key"), L("Coluna que identifica cada linha sem repetição.", "A column that identifies each row with no repeats.")),
     termo(L("Voltar atrás (rollback)", "Rollback"), L("Desfazer uma mudança e retornar à versão que funcionava.", "Undoing a change and returning to the version that worked."))],
    [cacar(L("Antes de publicar, a Mestra Garça revisa o arquivo. Marque as **duas** linhas com defeito", "Before publishing, Master Heron reviews the file. Mark the **two** faulty lines"), "publicar.sql", """
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE trechos (
  id bigint PRIMARY KEY,
  texto text NOT NULL,
  assunto text NOT NULL,
  modelo text NOT NULL,
  embedding vector(768)
);
«-- modelo usado: all-MiniLM-L6-v2, 384 números|-- model used: all-MiniLM-L6-v2, 384 numbers»
CREATE INDEX ON trechos
USING hnsw (embedding vector_l2_ops)
WITH (m = 16, ef_construction = 64);
«-- busca do site|-- the site's search»
SET hnsw.iterative_scan = strict_order;
SELECT id, texto FROM trechos
WHERE assunto = $2
ORDER BY embedding <=> $1
LIMIT 5;
""", ["vector(768)", "vector_l2_ops"], L("A coluna espera 768 números e o modelo gera 384: a primeira gravação daria erro. O índice é de euclidiana e a busca usa cosseno (`<=>`): nada daria erro, e o índice nunca seria usado. O segundo defeito é o perigoso.", "The column expects 768 numbers and the model makes 384: the first insert would fail. The index is Euclidean and the search uses cosine (`<=>`): nothing would fail, and the index would never be used. The second fault is the dangerous one."),
        [L("Quantos números o modelo produz? Está num comentário.", "How many numbers does the model make? It's in a comment."), L("A régua do índice precisa ser a da consulta: `<=>` é cosseno.", "The index's ruler has to be the query's: `<=>` is cosine.")],
        porques={"iterative_scan": L("Está certo: com filtro, o índice continua procurando até encher a lista.", "That's right: with a filter, the index keeps looking until the list fills up."), "PRIMARY KEY": L("Está certo: cada trecho precisa de um identificador.", "That's right: each chunk needs an identifier."), "<=>": L("A consulta usa cosseno, a medida combinada. Quem destoa é o índice.", "The query uses cosine, the agreed measure. The odd one out is the index."), "m = 16": L("São os valores de fábrica do pgvector. Bons para começar.", "Those are pgvector's defaults. Good to start with.")}),
     ordenar(L("A troca do modelo precisa acontecer sem a busca sair do ar. Ponha os passos em ordem", "The model has to be replaced without taking search down. Put the steps in order"),
        [L("Criar uma coluna nova para os vetores do modelo novo", "Add a new column for the new model's vectors"), L("Gerar os vetores novos aos poucos, com a busca antiga no ar", "Make the new vectors bit by bit, with the old search running"), L("Criar o índice da coluna nova", "Create the new column's index"), L("Comparar relevância e acerto das duas, com as mesmas perguntas", "Compare both for relevance and recall, with the same questions"), L("Passar a busca para a coluna nova", "Switch the search to the new column"), L("Apagar a coluna antiga, depois de uns dias sem problema", "Delete the old column, after a few days without trouble")],
        L("Os dois céus convivem, nunca se misturam. E a coluna antiga é o caminho de volta: só sai quando ninguém mais precisa dela. Enquanto as duas existem, todo texto novo ou mudado ganha os dois vetores.", "The two skies coexist and never mix. And the old column is the way back: it only goes once nobody needs it. While both exist, every new or changed text gets both vectors."),
        [L("Apagar é sempre o último passo.", "Deleting is always the last step."), L("Compare antes de trocar, não depois.", "Compare before switching, not after.")])],
    escolha(L("No relatório de entrega, qual frase é a mais honesta?", "In the delivery report, which sentence is the most honest?"),
        [(L("“A busca entende qualquer pergunta em português e inglês.”", "“The search understands any question in Portuguese and English.”"), False, L("Você viu o que aconteceu com o português neste modelo.", "You saw what happened to Portuguese with this model.")),
         (L("“97% de acerto e 4 de 5 úteis, em 60 perguntas em inglês.”", "“97% recall and 4 of 5 useful, on 60 questions in English.”"), True, L("Diz o quê, quanto, em quantas perguntas e em que idioma.", "It says what, how much, on how many questions and in which language.")),
         (L("“O índice HNSW garante 97% de acerto em todas as buscas.”", "“The HNSW index guarantees 97% recall on every search.”"), False, L("É uma média numa amostra. Umas buscas ficam bem abaixo.", "It's an average over a sample. Some searches fall well below."))],
        L("Número com amostra, idioma e data deixa a próxima pessoa conferir. Promessa sem condição só dura até a primeira pergunta difícil.", "A number with its sample, language and date lets the next person check it. An unconditional promise lasts until the first hard question."),
        [L("Qual das frases daria para conferir amanhã?", "Which sentence could you check tomorrow?"), L("Desconfie de “qualquer”, “todas” e “garante”.", "Be wary of “any”, “every” and “guarantees”.")]),
    L("Entregue com origem, modelo, medida, acerto, relevância, volta e limites. O próximo a cuidar do bando pode ser você.", "Deliver with source, model, measure, recall, relevance, a way back and limits. The next one to look after the flock may be you."),
    [escolha(L("Índice de euclidiana, consulta por cosseno, no pgvector. Qual é o sintoma?", "A Euclidean index, a cosine query, in pgvector. What's the symptom?"),
        [(L("O banco dá erro e recusa a consulta", "The database raises an error and refuses the query"), False, L("Seria até melhor: alguém perceberia.", "That would be better: someone would notice.")),
         (L("A consulta fica lenta, sem aviso", "The query is slow, with no warning"), True, L("O banco lê a tabela inteira, em silêncio.", "The database reads the whole table, silently.")),
         (L("As distâncias saem com o sinal trocado", "The distances come out with the wrong sign"), False, L("O sinal trocado é do operador de produto interno, `<#>`.", "The flipped sign belongs to the inner product operator, `<#>`."))],
        L("`EXPLAIN`, posto antes da consulta, mostra o plano do banco. Numa tabela grande, o nome do índice precisa aparecer ali.", "`EXPLAIN`, placed before the query, shows the database's plan. On a large table, the index's name has to appear there."),
        [L("O índice só ajuda quem usa a mesma régua.", "The index only helps whoever uses the same ruler."), L("Sem índice, o que o banco faz?", "With no index, what does the database do?")])], desafio=True))
