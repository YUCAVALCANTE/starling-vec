"""Confere todo o código do conteúdo, nos dois idiomas, com o mesmo programa que roda no navegador (js/python/preludio.py).
- exercício de Python: o código inicial não pode passar e a solução tem de passar;
- código só de leitura: precisa ser Python válido.
As bancadas e os céus são conferidos por ferramentas/conferir_bancadas.mjs.
Uso: python3 ferramentas/conferir_codigo.py (pede numpy)"""
import ast, json, runpy, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
rodar = runpy.run_path(str(RAIZ / "js/python/preludio.py"))["rodar"]
tx = lambda o, l: o if isinstance(o, str) else o[l]
falhas = []; n = {"python": 0, "leitura": 0}

def python(onde, ex):
    n["python"] += 1
    for l in ("pt", "en"):
        ped = lambda src: json.loads(rodar(json.dumps({"codigo": src, "casos": [{"antes": tx(c["antes"], l), "depois": tx(c["depois"], l), "espera": c["espera"]} for c in ex["casos"]]})))
        if ped(tx(ex["inicial"], l))["ok"]: falhas.append(f"{onde} [{l}]: o código inicial já passa")
        r = ped(tx(ex["solucao"], l))
        if not r["ok"]: falhas.append(f"{onde} [{l}]: a solução não passa: {[c for c in r['casos'] if not c['ok']]}")
def ver(onde, ex):
    if ex["tipo"] == "codigo": python(onde, ex)
    if ex["tipo"] == "cacar" and not ex["alvos"]: falhas.append(f"{onde}: sem alvo")
    for c in ex.get("contexto", []):
        if c["tipo"] == "codigo" and tx(c["arquivo"], "pt").endswith(".py"):
            n["leitura"] += 1
            for l in ("pt", "en"):
                try: ast.parse(tx(c["codigo"], l))
                except SyntaxError as e: falhas.append(f"{onde} [{l}]: código de leitura inválido: {e}")
for mid, m in C["missoes"].items():
    for k, ex in enumerate(m["etapas"] + [m["transf"]] + m["revisao"]): ver(f"{mid}.{k + 1}", ex)
for k, d in enumerate(C.get("projeto", {}).get("decisoes", [])):
    ver(f"projeto.{k + 1}", {"tipo": "escolha", **(d.get("lab") or {}), "contexto": d.get("contexto", [])})
print(", ".join(f"{v} {k}" for k, v in n.items()))
if falhas: print("FALHOU:\n  " + "\n  ".join(falhas)); sys.exit(1)
print("ok: todo o código confere nos dois idiomas")
