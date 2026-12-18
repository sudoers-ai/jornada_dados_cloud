# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), como o aluno faria.

    make testar-cenarios            abre, reprova, pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e roda PASTA/<c>.sh (a solução) e confere que passa;
                                    antes, roda cada PASTA/<c>.errada*.sh e confere que reprova

As soluções NÃO ficam neste repositório (público). O estado do aluno
(.cenarios.json e chamados/) é guardado e devolvido no fim.
"""
import contextlib
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios, lake                                     # noqa: E402
from liga.comum import C, F, R, V, BUCKET, OBJETO_BRONZE, duck, objeto_existe   # noqa: E402

ANSI = re.compile("\x1b\\[[0-9;]*m")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def script(caminho):
    r = subprocess.run(["bash", caminho], capture_output=True, text=True, cwd=RAIZ)
    return r.returncode, (r.stderr or r.stdout)


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    try:
        rodar("abrir", "0")
        lake.carregar()                           # a base precisa existir para os chamados
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            if rodar("conferir", c)[0] == 0:
                falhou(c, "a conferência passou com o chamado fechado")
            if rodar("abrir", c)[0] != 0:
                falhou(c, "não abriu")
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferência passou sem resolver")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                pasta = os.path.join(RAIZ, solucoes)
                for errada in sorted(f for f in os.listdir(pasta)
                                     if f.startswith(c + ".errada") and f.endswith(".sh")):
                    lake.carregar(); rodar("abrir", c)          # reseta o problema
                    script(os.path.join(pasta, errada))
                    if rodar("conferir", c)[0] == 0:
                        falhou(c, "a solução errada %s passou" % errada)
                    else:
                        print("  %s✅%s %s reprova %s" % (V, F, c, errada))
                sol = os.path.join(pasta, c + ".sh")
                if not os.path.isfile(sol):
                    falhou(c, "sem solução em %s" % sol)
                else:
                    lake.carregar(); rodar("abrir", c)          # reseta o problema
                    rc, saida = script(sol)
                    cod, ultima = rodar("conferir", c)
                    if cod != 0:
                        falhou(c, "a solução não passou: %s" % (ultima or saida[-160:]))
                    else:
                        print("  %s✅%s %s aprova a solução" % (V, F, c))
            rodar("abrir", "0")
        # sem estragar o resto: o dado de verdade continua inteiro
        lake.carregar()
        if not objeto_existe(OBJETO_BRONZE):
            falhou("-", "o dado base sumiu depois dos chamados")
        else:
            n = duck().execute("SELECT count(*) FROM read_parquet('s3://%s/%s')" % (BUCKET, OBJETO_BRONZE)).fetchone()[0]
            if n != 20000:
                falhou("-", "o dado base foi alterado (%s linhas)" % n)
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as soluções" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
