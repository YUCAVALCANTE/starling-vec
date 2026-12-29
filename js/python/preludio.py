"""Starling.vec: roda o código da pessoa contra cada caso do exercício. O mesmo arquivo roda no navegador (Pyodide) e no CI (ferramentas/conferir_codigo.py).

Um caso é um programa montado em três pedaços: antes (o que o exercício já traz pronto), o que a pessoa escreveu, e depois (a prova do jogo).
Todas as funções test_* são chamadas, uma a uma, como faria um executor de testes.
"""
import ast
import contextlib
import io
import json
import sys
import traceback

SISTEMA, SEU, PROVA = "sistema.py", "seu_codigo.py", "prova.py"


class MuitaSaida(BaseException):
    """O texto passou do limite: quase sempre um print dentro de um laço sem fim."""


class _Saida(io.StringIO):
    def write(self, s):
        if self.tell() + len(s) > 20_000:
            raise MuitaSaida("print")
        return super().write(s)


def _curto(v):
    r = repr(v)
    return r if len(r) <= 90 else r[:87] + "..."


def _explica(e, fontes):
    """Para um assert que falhou: a linha e o valor que apareceu do lado esquerdo."""
    tb = e.__traceback__
    ultimo = None
    while tb:
        if tb.tb_frame.f_code.co_filename in fontes:
            ultimo = tb
        tb = tb.tb_next
    if ultimo is None:
        return None, None, None, None
    arq, n, q = ultimo.tb_frame.f_code.co_filename, ultimo.tb_lineno, ultimo.tb_frame
    linha = fontes[arq].split("\n")[n - 1].strip()
    deu = None
    if isinstance(e, AssertionError):
        try:
            no = ast.parse(linha).body[0]
            if isinstance(no, ast.Assert) and isinstance(no.test, ast.Compare):
                deu = _curto(eval(compile(ast.Expression(no.test.left), "<valor>", "eval"), q.f_globals, q.f_locals))
        except Exception:
            deu = None
    return arq, n, linha, deu


def _caso(c, aluno):
    fontes = {SISTEMA: c.get("antes") or "", SEU: aluno, PROVA: c.get("depois") or ""}
    ns = {"__name__": "bando"}
    try:
        for arq in (SISTEMA, SEU, PROVA):
            if fontes[arq].strip():
                exec(compile(fontes[arq], arq, "exec"), ns)
        testes = [(k, v) for k, v in ns.items() if k.startswith("test") and callable(v)]
        if not testes:
            return {"estado": "semteste"}
        for _, t in testes:
            t()
        return {"estado": "passou", "testes": len(testes)}
    except (Exception, MuitaSaida, SystemExit) as e:
        if isinstance(e, SyntaxError):
            return {"estado": "erro", "tipo": type(e).__name__, "msg": str(e.msg), "linha": e.lineno, "arq": e.filename}
        arq, n, linha, deu = _explica(e, fontes)
        return {"estado": "falhou" if isinstance(e, AssertionError) else "erro", "tipo": type(e).__name__, "msg": str(e)[:200], "linha": n, "arq": arq, "codigo": linha, "deu": deu}


def _espera(c, r):
    """O caso saiu como o exercício pede? Um teste só reprova de verdade quando o assert falha ou quando o próprio sistema quebra."""
    if c["espera"] == "passa":
        return r["estado"] == "passou"
    return r["estado"] == "falhou" or (r["estado"] == "erro" and r.get("arq") == SISTEMA)


def rodar(pedido):
    p = json.loads(pedido)
    saida, casos = _Saida(), []
    sys.setrecursionlimit(1000)
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(io.StringIO()):
        for c in p["casos"]:
            r = _caso(c, p["codigo"])
            r["ok"] = _espera(c, r)
            casos.append(r)
    return json.dumps({"ok": all(c["ok"] for c in casos), "casos": casos, "saida": saida.getvalue()[:2000]}, ensure_ascii=False)
