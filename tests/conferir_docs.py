# -*- coding: utf-8 -*-
"""
Confere se a documentação e a estrutura batem. Roda sem Docker e sem o lab:

    python3 tests/conferir_docs.py

O que é conferido:
  1. todo link relativo e toda imagem citada nos .md existe;
  2. todo make <alvo> citado existe no Makefile;
  3. todo e=<etapa> citado é uma etapa da trilha (0 a 6);
  4. cada etapa da trilha (1 a 6) tem a sua pasta trilha/NN_.../README.md;
  5. cada chamado em cenarios/ tem chamado.md (com '# ' e '**De:**'),
     dica1..3.md e cenario.py.
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "trabalho", "chamados", "dados", "node_modules"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


# 1. links e imagens ------------------------------------------------------
n_links = 0
for arq in arquivos(".md"):
    texto = ler(arq)
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. comandos make e etapas -------------------------------------------
_makefiles = ler("Makefile")
if os.path.isfile(os.path.join(RAIZ, "liga.mk")):     # alvos vindos do include liga.mk
    _makefiles += "\n" + ler("liga.mk")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _makefiles, re.M))
ETAPAS = {str(n) for n in range(0, 7)} | {"N"}
n_make = 0
for arq in arquivos(".md"):
    texto = ler(arq)
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git", "install"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: make %s nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e not in ETAPAS:
                erros.append("%s: make ... e=%s: a trilha vai de 0 a 6" % (arq, e))

# 4. trilha ----------------------------------------------------------------
n_trilha = 0
for n in range(1, 7):
    achados = [p for p in os.listdir(os.path.join(RAIZ, "trilha"))
               if re.match(r"%02d_" % n, p)] if os.path.isdir(os.path.join(RAIZ, "trilha")) else []
    if not achados or not os.path.isfile(os.path.join(RAIZ, "trilha", achados[0], "README.md")):
        erros.append("falta o roteiro da etapa %d (trilha/%02d_.../README.md)" % (n, n))
    else:
        n_trilha += 1

# 5. chamados --------------------------------------------------------------
n_cen = 0
cendir = os.path.join(RAIZ, "cenarios")
for c in sorted(os.listdir(cendir)) if os.path.isdir(cendir) else []:
    pasta = os.path.join(cendir, c)
    if not os.path.isdir(pasta) or not os.path.isfile(os.path.join(pasta, "chamado.md")):
        continue
    n_cen += 1
    texto = ler(os.path.join("cenarios", c, "chamado.md"))
    if not texto.startswith("# ") or not re.search(r"^\*\*De:\*\*", texto, re.M):
        erros.append("cenarios/%s/chamado.md sem '# Titulo' ou sem '**De:**'" % c)
    for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py"):
        if not os.path.isfile(os.path.join(pasta, arq)):
            erros.append("falta cenarios/%s/%s" % (c, arq))

# a resposta da trilha nao fica no repositorio publico: nem alvo make, nem
# arquivo, nem a oferta dela nos textos
_ALVO = "gabarito"
if re.search(r"^%s[\w-]*:" % _ALVO, open(os.path.join(RAIZ, "Makefile"), encoding="utf-8").read(), re.M):
    erros.append("Makefile: o alvo %s* nao volta ao repositorio publico" % _ALVO)
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "carga", "tests")]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_pasta, _n), RAIZ).replace(os.sep, "/")
        if _rel.startswith(_ALVO + "/") or _n.startswith(_ALVO):
            erros.append("%s: a resposta da trilha nao fica no repositorio publico" % _rel)
        elif _n.endswith((".md", ".py", ".sh", ".txt", ".ipynb")):
            with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
                if "make " + _ALVO in _fh.read():
                    erros.append("%s: oferece make %s" % (_rel, _ALVO))

# a secao de ajuda que o «Travou?» manda ler tem de existir no curso
_titulos, _citadas = set(), []
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "tests")]
    for _n in _nomes:
        if not _n.endswith((".md", ".py")):
            continue
        with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos |= {re.sub(r"^#{1,6}\s+\W*", "", l).strip()
                         for l in _txt.splitlines() if re.match(r"#{1,6}\s", l)}
        _citadas += [(os.path.relpath(os.path.join(_pasta, _n), RAIZ), c)
                     for c in re.findall(r"Leia o «([^»]+)» d[oa] ", _txt)]
for _arq, _nome in _citadas:
    if _nome not in _titulos:
        erros.append("%s: manda ler «%s», que nao e titulo de secao do curso" % (_arq, _nome))

print("links: %d   comandos make: %d   etapas: %d   chamados: %d" % (n_links, n_make, n_trilha, n_cen))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentação e estrutura consistentes.%s" % (V, F))
