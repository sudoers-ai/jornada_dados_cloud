# -*- coding: utf-8 -*-
"""
A prova de cada etapa da trilha. Olha o ESTADO do seu trabalho (os arquivos
em trabalho/ e os objetos no object storage), nunca o que voce digitou.

    make conferir e=1      uma etapa
    make conferir          todas

Cada etapa devolve (linhas do relatorio, pendencias). Sem pendencias, passou.
Os dados sao deterministicos: o repositorio refaz a conta certa na sua
maquina e compara. As etapas de decisao (1, 3 e 6) pedem uma resposta que so
voce grava (o padrao "Sua vez").
"""
import csv
import json
import os
import sys

from liga.comum import (A, C, F, N, R, V, BUCKET, OBJETO_BRONZE, PRECOS, TRABALHO,
                        boto, duck, milhar, objeto_existe, pyarrow_fs)
from liga.etapas import ETAPAS, TITULO, roteiro

NUMEROS = [n for n, _, _ in ETAPAS]


# -------------------------------------------------------------- utilidades
class Relatorio:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)

    def aviso(self, texto):
        self.linhas.append("  %s⚠️ %s %s" % (A, F, texto))


def arquivo_trabalho(nome):
    return os.path.join(TRABALHO, nome)


def tem_trabalho(nome):
    return os.path.isfile(arquivo_trabalho(nome))


def ler_trabalho(nome):
    with open(arquivo_trabalho(nome), encoding="utf-8") as fh:
        return fh.read()


def ler_csv(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def sua_vez(rel, nome, assunto):
    """Checa a resposta que so o aluno grava (o padrao 'Sua vez')."""
    if not tem_trabalho(nome):
        rel.erro("falta a sua resposta em trabalho/%s (a parte 'Sua vez' do roteiro: %s)" % (nome, assunto))
        return
    texto = ler_trabalho(nome)
    limpo = texto.replace("(preencha)", "").strip()
    if "(preencha)" in texto or len(limpo) < 60:
        rel.erro("trabalho/%s ainda está no modelo ou muito curto: escreva a sua resposta (%s)" % (nome, assunto))
    else:
        rel.ok("'Sua vez' respondida em trabalho/%s" % nome)


# ============================================================== etapa 1
def etapa1():
    rel = Relatorio()
    if not objeto_existe(OBJETO_BRONZE):
        rel.erro("o data lake está vazio: suba os dados para o object storage com make lake-carregar",
                 "é esse objeto, e não o container, que guarda o dado da Liga")
        return rel
    rel.ok("o dado está no object storage: s3://%s/%s" % (BUCKET, OBJETO_BRONZE))

    # dois motores leem o MESMO objeto (compute separado do storage)
    con = duck()
    uri = "s3://%s/%s" % (BUCKET, OBJETO_BRONZE)
    n_duck = con.execute("SELECT count(*) FROM read_parquet('%s')" % uri).fetchone()[0]
    import pyarrow.parquet as pq
    n_arrow = pq.read_table("%s/%s" % (BUCKET, OBJETO_BRONZE), filesystem=pyarrow_fs()).num_rows
    if n_duck == n_arrow and n_duck > 0:
        rel.ok("dois motores leem o mesmo objeto e veem o mesmo: %s linhas (DuckDB e pyarrow)" % milhar(n_duck))
    else:
        rel.erro("os dois motores não leem o mesmo objeto (DuckDB=%s, pyarrow=%s)" % (n_duck, n_arrow))

    # a consulta do aluno x a referencia
    esperado = con.execute(
        "SELECT uf, count(*), round(sum(valor_total),2) FROM read_parquet('%s') "
        "WHERE status='entregue' GROUP BY uf ORDER BY uf" % uri
    ).fetchall()
    esperado = sorted((str(u).upper(), int(p), round(float(f), 2)) for u, p, f in esperado)

    if not tem_trabalho("01_consulta.sql"):
        rel.erro("falta a sua consulta em trabalho/01_consulta.sql",
                 "escreva a consulta que responde faturamento e pedidos por UF (só os entregues)")
    else:
        sql = ler_trabalho("01_consulta.sql").strip().rstrip(";")
        try:
            got = con.execute(sql).fetchall()
            got = sorted((str(r[0]).upper(), int(r[1]), round(float(r[2]), 2))
                         for r in got if len(r) >= 3)
        except Exception as e:                       # noqa: BLE001
            got, erro_sql = None, str(e).splitlines()[-1][:160]
            rel.erro("a sua consulta não rodou: %s" % erro_sql,
                     "ela deve ler de '%s' e devolver uf, pedidos, faturamento" % uri)
        if got is not None:
            if got == esperado:
                rel.ok("a sua consulta bate com a referência: %d UFs, %s pedidos entregues"
                       % (len(esperado), milhar(sum(p for _, p, _ in esperado))))
            else:
                rel.erro("a sua consulta não bate com a referência (esperado %d linhas uf/pedidos/faturamento)"
                         % len(esperado),
                         "esperado: %s" % esperado,
                         "o seu:    %s" % got)
    sua_vez(rel, "01_sua_vez.md", "por que o dado sobrevive quando o compute é destruído")
    return rel


# ============================================================== etapa 2
FORMAS = {"gerenciado", "serverless", "cluster"}


def _num(v):
    return float(str(v).replace(",", ".").strip())


def etapa2():
    rel = Relatorio()
    nome = "02_tempo.csv"
    if not tem_trabalho(nome):
        rel.erro("falta a tabela de tempo em trabalho/%s" % nome,
                 "monte uma linha por forma: gerenciado, serverless e cluster")
        return rel
    try:
        linhas = ler_csv(arquivo_trabalho(nome))
    except Exception as e:                           # noqa: BLE001
        rel.erro("não consegui ler trabalho/%s: %s" % (nome, str(e)[:120]))
        return rel

    col = {"forma", "replicas", "janela_min", "uso_min", "ocioso_min", "cobranca"}
    faltam = col - set(linhas[0].keys() if linhas else [])
    if faltam:
        rel.erro("faltam colunas em %s: %s" % (nome, ", ".join(sorted(faltam))),
                 "as colunas são: forma, replicas, janela_min, uso_min, ocioso_min, cobranca")
        return rel

    por_forma = {str(l["forma"]).strip().lower(): l for l in linhas}
    if set(por_forma) != FORMAS:
        rel.erro("as formas têm que ser exatamente: gerenciado, serverless, cluster (achei: %s)"
                 % ", ".join(sorted(por_forma)))
        return rel
    rel.ok("as três formas estão na tabela: gerenciado, serverless, cluster")

    for forma in sorted(FORMAS):
        l = por_forma[forma]
        try:
            rep, jan, uso, ocioso = _num(l["replicas"]), _num(l["janela_min"]), _num(l["uso_min"]), _num(l["ocioso_min"])
        except ValueError:
            rel.erro("%s: replicas, janela_min, uso_min e ocioso_min têm que ser números" % forma)
            continue
        if abs(ocioso - (jan - uso)) > 0.5:
            rel.erro("%s: o tempo ocioso não fecha (janela %g - uso %g deveria dar %g, e você pôs %g)"
                     % (forma, jan, uso, jan - uso, ocioso))
            continue
        if not str(l["cobranca"]).strip():
            rel.erro("%s: diga o modelo de cobrança (por tempo ligado, por uso...)" % forma)
            continue
        rel.ok("%s: coerente (ligado %g min, uso %g min, ocioso %g min, %d máquina(s))"
               % (forma, jan, uso, ocioso, int(rep)))

    # a historia tem que bater: gerenciado fica muito ocioso; serverless, nada; cluster usa varias maquinas
    try:
        g, s, c = por_forma["gerenciado"], por_forma["serverless"], por_forma["cluster"]
        if _num(g["ocioso_min"]) <= _num(g["uso_min"]):
            rel.erro("o gerenciado fica SEMPRE ligado: o tempo ocioso devia ser muito maior que o de uso")
        if _num(s["ocioso_min"]) != 0:
            rel.erro("o serverless liga só para o job: o tempo ocioso devia ser 0")
        if _num(c["replicas"]) <= 1:
            rel.erro("o cluster roda em várias máquinas: replicas devia ser maior que 1")
        if not rel.pend:
            rel.ok("a história fecha: ocioso alto no gerenciado, zero no serverless, várias máquinas no cluster")
    except (KeyError, ValueError):
        pass
    return rel


# ============================================================== etapa 3
REF3 = {
    "object storage":            {"aws": ["s3"], "azure": ["blob"], "gcp": ["cloud storage", "gcs"]},
    "data warehouse":            {"aws": ["redshift"], "azure": ["synapse"], "gcp": ["bigquery"]},
    "processamento spark/batch": {"aws": ["emr"], "azure": ["hdinsight", "databricks"], "gcp": ["dataproc"]},
    "orquestracao":              {"aws": ["step functions", "mwaa", "airflow"],
                                  "azure": ["data factory", "adf"],
                                  "gcp": ["composer", "workflows", "airflow"]},
    "mensageria/streaming":      {"aws": ["kinesis", "msk"], "azure": ["event hubs", "event hub"],
                                  "gcp": ["pub/sub", "pubsub"]},
    "banco relacional gerenciado": {"aws": ["rds"], "azure": ["sql database", "azure sql"],
                                    "gcp": ["cloud sql"]},
    "funcao serverless":         {"aws": ["lambda"], "azure": ["functions", "azure functions"],
                                  "gcp": ["cloud functions", "cloud run functions", "functions"]},
    "gestao de segredos":        {"aws": ["secrets manager", "kms"], "azure": ["key vault", "keyvault"],
                                  "gcp": ["secret manager"]},
}


def _casa(valor, aceitos):
    v = str(valor or "").strip().lower()
    return bool(v) and any(a in v for a in aceitos)


def etapa3():
    rel = Relatorio()
    nome = "03_equivalencia.csv"
    if not tem_trabalho(nome):
        rel.erro("falta a tabela de equivalência em trabalho/%s" % nome,
                 "uma linha por componente da Liga, com o serviço de cada provedor")
        return rel
    linhas = ler_csv(arquivo_trabalho(nome))
    cols = set(linhas[0].keys()) if linhas else set()
    if not {"componente", "aws", "azure", "gcp"} <= cols:
        rel.erro("as colunas de %s são: componente, aws, azure, gcp" % nome)
        return rel
    por_comp = {str(l["componente"]).strip().lower(): l for l in linhas}

    faltando = [c for c in REF3 if c not in por_comp]
    if faltando:
        rel.erro("faltam componentes da Liga: %s" % ", ".join(faltando),
                 "os componentes estão no roteiro da etapa 3")
    certos = 0
    for comp, provs in REF3.items():
        if comp not in por_comp:
            continue
        l = por_comp[comp]
        ruins = [p for p in ("aws", "azure", "gcp") if not _casa(l.get(p), provs[p])]
        if ruins:
            rel.erro("%s: o serviço de %s não confere" % (comp, ", ".join(ruins)))
        else:
            certos += 1
    if certos == len(REF3) and not faltando:
        rel.ok("os %d componentes da Liga têm correspondente certo em AWS, Azure e Google Cloud" % len(REF3))
    elif certos:
        rel.ok("%d de %d componentes com os três correspondentes certos" % (certos, len(REF3)))
    sua_vez(rel, "03_sua_vez.md", "o que mais prende a Liga a um provedor (lock-in)")
    return rel


# ============================================================== etapa 4
def _precos():
    tab = {}
    for l in ler_csv(os.path.join(PRECOS, "precos.csv")):
        tab[(l["servico"].strip(), l["regiao"].strip())] = float(l["preco_usd"])
    return tab


def _cenarios():
    return ler_csv(os.path.join(PRECOS, "cenarios.csv"))


def custo_referencia(cen, precos):
    r = cen["regiao"].strip()
    def p(serv):
        return precos[(serv, r)]
    total = (float(cen["armazenamento_gb"]) * p("armazenamento_gb_mes")
             + float(cen["egress_gb"]) * p("egress_gb")
             + float(cen["compute_horas"]) * p("compute_hora")
             + float(cen["requisicoes_milhares"]) * p("requisicoes_1k"))
    return round(total, 2)


def etapa4():
    rel = Relatorio()
    nome = "04_estimativa.csv"
    precos, cenarios = _precos(), _cenarios()
    ref = {c["cenario"].strip(): custo_referencia(c, precos) for c in cenarios}
    if not tem_trabalho(nome):
        rel.erro("falta a sua estimativa em trabalho/%s" % nome,
                 "uma linha por cenário: cenario, custo_mensal_usd (use a planilha precos/precos.csv)")
        return rel
    linhas = ler_csv(arquivo_trabalho(nome))
    cols = set(linhas[0].keys()) if linhas else set()
    if not {"cenario", "custo_mensal_usd"} <= cols:
        rel.erro("as colunas de %s são: cenario, custo_mensal_usd" % nome)
        return rel
    seu = {str(l["cenario"]).strip(): l["custo_mensal_usd"] for l in linhas}
    for cen, esperado in ref.items():
        if cen not in seu:
            rel.erro("falta o cenário '%s' na sua estimativa" % cen)
            continue
        try:
            valor = _num(seu[cen])
        except ValueError:
            rel.erro("%s: custo_mensal_usd tem que ser um número" % cen)
            continue
        if abs(valor - esperado) <= max(0.01, esperado * 0.01):
            rel.ok("%s: US$ %.2f/mês, fecha com a planilha do repositório" % (cen, esperado))
        else:
            rel.erro("%s: a sua conta (US$ %.2f) não fecha com a planilha (US$ %.2f)"
                     % (cen, valor, esperado),
                     "some armazenamento + egress + compute + requisições, aos preços de precos/precos.csv")
    return rel


# ============================================================== etapa 5
def etapa5():
    rel = Relatorio()
    import botocore
    if not objeto_existe(OBJETO_BRONZE):
        rel.erro("o data lake está vazio: rode make lake-carregar antes (a prova lê um objeto)")
        return rel
    nome = "05_chave.json"
    if not tem_trabalho(nome):
        rel.erro("falta a chave de leitura em trabalho/%s" % nome,
                 "escreva a política em trabalho/05_politica.json e rode: make chave f=trabalho/05_politica.json")
        return rel
    try:
        chave = json.loads(ler_trabalho(nome))
        ak, sk = chave["access_key"], chave["secret_key"]
    except (ValueError, KeyError):
        rel.erro("trabalho/05_chave.json precisa ter access_key e secret_key")
        return rel
    if ak == "cloud-admin":
        rel.erro("essa é a chave de administrador: crie uma chave SÓ de leitura (menor privilégio)")
        return rel
    cli = boto(ak, sk)
    # leitura: tem que funcionar
    try:
        cli.get_object(Bucket=BUCKET, Key=OBJETO_BRONZE)
        rel.ok("a chave de leitura LÊ o lake (get_object em %s)" % OBJETO_BRONZE)
    except botocore.exceptions.ClientError as e:
        rel.erro("a chave de leitura não conseguiu LER o lake: %s" % e.response["Error"].get("Code", "?"),
                 "a política precisa permitir s3:GetObject no bucket %s" % BUCKET)
        return rel
    # escrita: tem que ser NEGADA
    try:
        cli.put_object(Bucket=BUCKET, Key="bronze/_tentativa_de_escrita.txt", Body=b"nao deveria entrar")
        rel.erro("a chave de leitura CONSEGUIU ESCREVER: a política está permissiva demais",
                 "tire s3:PutObject (e qualquer s3:*) da política: leitura é só Get/List")
        boto().delete_object(Bucket=BUCKET, Key="bronze/_tentativa_de_escrita.txt")
    except botocore.exceptions.ClientError as e:
        if e.response["Error"].get("Code") in ("AccessDenied", "AccessDeniedException"):
            rel.ok("a escrita foi NEGADA (AccessDenied): a chave respeita o menor privilégio")
        else:
            rel.erro("a escrita falhou por outro motivo (%s): confira a política"
                     % e.response["Error"].get("Code", "?"))
    return rel


# ============================================================== etapa 6
SECOES_ADR = ["contexto", "alternativas", "decisão", "consequências"]
REQUISITOS = {"escala": ["escala", "elasticid", "volume", "pico"],
              "custo": ["custo", "finops", "us$", "preço", "preco"],
              "localização": ["localiz", "região", "regiao", "residência", "residencia", "latência", "latencia"]}


def etapa6():
    rel = Relatorio()
    nome = "06_adr.md"
    if not tem_trabalho(nome):
        rel.erro("falta o seu ADR em trabalho/%s" % nome,
                 "parta do modelo templates/adr.md e registre a arquitetura escolhida")
        return rel
    texto = ler_trabalho(nome)
    baixo = texto.lower()
    if "(preencha)" in baixo or len(texto.strip()) < 400:
        rel.erro("o ADR ainda está no modelo (tem '(preencha)') ou está curto demais",
                 "troque cada (preencha) pela decisão da Liga; um bom ADR cabe numa página")
        return rel
    faltam = [s for s in SECOES_ADR if s not in baixo]
    if faltam:
        rel.erro("o ADR não tem a(s) seção(ões): %s" % ", ".join(faltam),
                 "um ADR tem Contexto, Alternativas consideradas, Decisão e Consequências")
    else:
        rel.ok("o ADR tem as seções de um ADR (contexto, alternativas, decisão, consequências)")
    for req, chaves in REQUISITOS.items():
        if any(k in baixo for k in chaves):
            rel.ok("o ADR trata do requisito de %s" % req)
        else:
            rel.erro("o ADR não trata do requisito de %s" % req,
                     "a decisão precisa atender escala, custo e localização")
    return rel


# -------------------------------------------------------------- despacho
FUNCOES = {1: etapa1, 2: etapa2, 3: etapa3, 4: etapa4, 5: etapa5, 6: etapa6}


def examinar(n):
    return FUNCOES[n]()


def conferiu(n=None, silencioso=True):
    if n in (None, "", "todas"):
        return all(conferiu(k, silencioso) for k in NUMEROS)
    n = int(n)
    rel = examinar(n)
    if not silencioso:
        print()
        print("%sConferindo a etapa %d - %s%s (%s)" % (N, n, TITULO[n], F, roteiro(n)))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s❌ %d pendência(s) na etapa %d.%s Corrija e confira de novo." % (R, len(rel.pend), n, F))
        else:
            print("%s✅ Etapa %d conferida.%s" % (V, n, F))
        print()
    return not rel.pend


def main():
    alvo = sys.argv[1] if len(sys.argv) > 1 else "todas"
    return 0 if conferiu(alvo, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
