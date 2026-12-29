"""Gera conteudo/textos.json, conteudo/vetores.bin (textos em inglês) e conteudo/vetores-pt.bin (os mesmos textos em português).

Os textos são os glossários de oito jogos da Code Fauna, escritos nos dois idiomas (CC BY-NC-SA 4.0). Os vetores vêm do modelo
aberto sentence-transformers/all-MiniLM-L6-v2 (Apache 2.0, 384 números por texto, treinado com textos em inglês), em ONNX.
Não roda no CI, porque precisa do modelo (90 MB):
  curl -LO https://chroma-onnx-models.s3.amazonaws.com/all-MiniLM-L6-v2/onnx.tar.gz   # sha256 913d7300ceae3b2dbc2c50d1de4baacab4be7b9380491c27fab7418616a16ec3
  pip install numpy onnxruntime "tokenizers<0.22"
  python3 ferramentas/gerar_vetores.py PASTA_DO_MODELO PASTA_COM_OS_REPOSITORIOS"""
import json, re, sys
from pathlib import Path
import numpy as np, onnxruntime as ort
from tokenizers import Tokenizer
RAIZ = Path(__file__).resolve().parent.parent
ANTIGOS = ["gecko-test", "heron-arch", "koala-app", "orca-ml", "axolotl-dl", "collie-dev"]; NOVOS = ["eel-grid", "bear-price"]
# perguntas de teste, escritas para este jogo; True = sobre os assuntos que chegam depois
CONSULTAS = [
 ("Como desfazer uma versão com problema?", "How do I undo a bad release?", 0), ("O modelo decorou os dados de treino", "The model memorised the training data", 0),
 ("Como saber se um teste é confiável?", "How do I know if a test can be trusted?", 0), ("O que acontece quando dois serviços não se alcançam?", "What happens when two services can't reach each other?", 0),
 ("Texto que tenta dar ordens ao agente", "Text that tries to give the agent orders", 0), ("Não quero alarme falso", "I don't want false alarms", 0),
 ("Guardar uma cópia para responder mais rápido", "Keeping a copy to answer faster", 0), ("Mostrar uma lista comprida no celular sem travar", "Showing a long list on a phone without freezing", 0),
 ("O modelo trata grupos de pessoas de um jeito injusto?", "Is the model unfair to some groups of people?", 0), ("Mudar código velho sem quebrar nada", "Changing old code without breaking anything", 0),
 ("Quem pode ver os dados pessoais?", "Who can see personal data?", 0), ("Pôr uma versão nova no ar aos poucos", "Releasing a new version gradually", 0),
 ("Prestar atenção nas palavras importantes da frase", "Paying attention to the important words in a sentence", 0), ("Um defeito que aparece só às vezes", "A bug that only shows up sometimes", 0),
 ("Escolher entre duas arquiteturas", "Choosing between two architectures", 0), ("O passo do aprendizado está grande demais", "The learning step is too big", 0),
 ("Senha guardada no lugar errado", "A password stored in the wrong place", 0), ("Os dados de hoje são diferentes dos de ontem", "Today's data looks different from yesterday's", 0),
 ("Botões que funcionam com leitor de tela", "Buttons that work with a screen reader", 0), ("Mandar mensagens entre partes do sistema", "Sending messages between parts of the system", 0),
 ("Reconhecer objetos em uma foto", "Recognising objects in a photo", 0), ("Escrever o que foi decidido e por quê", "Writing down what was decided and why", 0),
 ("Quanto cada pão que eu vendo me custa?", "How much does each loaf I sell cost me?", 1), ("Por que a conta de luz subiu?", "Why did my electricity bill go up?", 1),
 ("Vender a energia que sobra do telhado", "Selling spare energy from my roof", 1), ("Dar desconto sem ter prejuízo", "Giving a discount without losing money", 1),
 ("O que fazer quando falta luz no bairro?", "What happens when the power goes out in my area?", 1), ("Quantos bolos preciso vender para pagar as contas do mês?", "How many cakes must I sell to pay the monthly bills?", 1),
 ("O disjuntor desarma quando ligo o chuveiro", "The breaker trips when I turn on the shower", 1), ("Guardar energia para usar à noite", "Storing energy to use at night", 1),
]
def limpa(s, l): return re.sub(r"[*`]", "", s if isinstance(s, str) else s[l]).replace("\n", " ").strip()
def vetores(M, txt):
    t, s = M; o = []
    for i in range(0, len(txt), 32):
        e = [t.encode(x).ids[:256] for x in txt[i:i + 32]]; m = max(map(len, e)); I = np.array([x + [0] * (m - len(x)) for x in e]); A = np.array([[1] * len(x) + [0] * (m - len(x)) for x in e])
        h = s.run(None, {"input_ids": I, "attention_mask": A, "token_type_ids": np.zeros_like(I)})[0]
        v = (h * A[..., None]).sum(1) / A.sum(1)[:, None]; o.append(v / np.linalg.norm(v, axis=1)[:, None])
    return np.vstack(o)
def main(modelo, repos):
    T, visto = [], set()
    for g in ANTIGOS + NOVOS:
        for m in json.loads((Path(repos) / g / "conteudo/jogo.json").read_text(encoding="utf-8"))["missoes"].values():
            for x in m.get("termos") or []:
                k = (g, limpa(x["t"], "en").lower())
                if k in visto: continue
                visto.add(k); T.append({"j": g, "t": {l: limpa(x["t"], l) for l in ("pt", "en")}, "d": {l: limpa(x["d"], l) for l in ("pt", "en")}})
    t = Tokenizer.from_file(f"{modelo}/tokenizer.json"); t.no_truncation(); t.no_padding(); M = (t, ort.InferenceSession(f"{modelo}/model.onnx", providers=["CPUExecutionProvider"]))
    V = {l: vetores(M, [f"{x['t'][l]}: {x['d'][l]}" for x in T] + [q[l == "en"] for q in CONSULTAS]) for l in ("pt", "en")}
    esc = {l: float(np.abs(V[l]).max()) for l in V}
    for l, f in (("en", "vetores.bin"), ("pt", "vetores-pt.bin")): (RAIZ / "conteudo" / f).write_bytes(np.round(V[l] / esc[l] * 32767).astype("<i2").tobytes())
    info = {"modelo": "all-MiniLM-L6-v2", "d": 384, "n": len(T), "antigos": sum(x["j"] in ANTIGOS for x in T), "escala": esc["en"], "escalaPt": esc["pt"]}
    (RAIZ / "conteudo/textos.json").write_text(json.dumps({**info, "textos": T, "consultas": [{"pt": p, "en": e, **({"nova": True} if n else {})} for p, e, n in CONSULTAS]}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(info)
if __name__ == "__main__": main(*sys.argv[1:3])
