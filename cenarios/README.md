# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container do lab). Um pré-requisito que falta vira
`Recusa("o que fazer")`. O estado do aluno fica em `.cenarios.json` e na pasta `chamados/`, os
dois fora do git. O problema vive no object storage (prefixos e chaves de acesso que o chamado
cria) e é desfeito pelo `desfazer()`.

## Os níveis

* **🟢 Júnior (`j1`–`j3`):** o pedido diz o que está errado e onde olhar. A conferência aponta o problema.
* **🟡 Pleno (`p1`–`p3`):** o pedido traz só o sintoma; a causa fica escondida.
* **🔴 Sênior (`s1`–`s3`):** o pedido diz o que precisa acontecer, e o como é decisão do aluno.

## As regras

* **Nenhum atalho resolve.** O defeito vive numa peça nova (um prefixo ou uma chave de acesso que o
  chamado cria), que nem o `make gabarito` nem o `make lake-carregar` consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **Sem estragar o resto:** a conferência também checa que o dado de verdade continua intacto.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior (entrega 1)

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `j1` | "Quem só devia ler apagou um arquivo" | a chave de leitura foi criada com acesso total (`s3:*`) | o arquivo volta (há cópia em `.lixeira/`) e a `chave-leitura` só lê |
| `j2` | "O bucket do lake está aberto para a internet" | o acesso anônimo do bucket ficou como `download` | o acesso anônimo é fechado e o dado continua para quem tem credencial |
| `j3` | "O lake encheu de arquivos de teste" | um job de teste deixou lixo em `bronze/` | `bronze/` fica só com o `pedidos.parquet`, e os 20.000 pedidos intactos |

A conferência reprova também quem resolve pela metade: restaurar o arquivo mas deixar a chave
permissiva, ou fechar a chave sem restaurar (`j1`); deixar o bucket público (`j2`); apagar o dado
de verdade junto com o lixo, ou deixar lixo para trás (`j3`).

## Os três do Pleno (entrega 2)

O pedido traz só o sintoma; a causa fica escondida. Os de custo (`p1`, `p3`) usam a planilha
`precos/precos.csv` (com data e fonte), então a conta fecha igual em qualquer máquina.

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `p1` | "A fatura veio três vezes maior" | a linha de egress da fatura está inflada (saída de dados disparada) | a fatura `custos/fatura.csv`, aos preços da planilha (us-east-1), fecha no orçado (US$ 70,80/mês) |
| `p2` | "A nossa senha está exposta em algum lugar do lake" | um `.env` com o segredo em texto puro foi subido para o lake | nenhum objeto do lake guarda o segredo, e o dado continua intacto |
| `p3` | "Mudaram o lake para o Brasil e a conta pesou" | o uso foi para `sa-east-1` sem precisar (job batch) | o plano `custos/plano.csv` volta a `us-east-1` e fecha no valor antigo (US$ 90,40/mês) |

## Os três do Sênior (entrega 2)

O pedido diz o que precisa acontecer; o como é decisão do aluno.

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `s1` | "E se tivermos que trocar de provedor?" | a tabela analítica está num formato proprietário (lock-in) | a stack passa a um formato aberto e há um plano de saída cobrindo os três provedores |
| `s2` | "Ninguém deveria usar a chave de administrador no dia a dia" | tudo usa a chave `cloud-admin` (pode tudo) | existem `chave-bi` (só lê) e `chave-ingestao` (escreve só em `bronze/`, não lê `rh/`) |
| `s3` | "Provem que conseguimos reerguer o lake em outra região" | não há cópia do lake noutra região | o bucket `liga-lake-dr` tem o lake idêntico (byte a byte) e o original continua no ar |

A conferência reprova quem resolve pela metade: egress reduzido mas fora do orçado (`p1`); segredo
movido mas ainda no lake (`p2`); região trocada só em parte, ou região fora da planilha (`p3`);
formato aberto sem o plano de saída, ou plano sem trocar o formato (`s1`); chave de ingestão com
acesso total, ou chave de BI que escreve (`s2`); cópia vazia, ou `mv` que derruba o original (`s3`).

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.sh (a solução) e confere que passa
```

Com `s=PASTA`, cada `PASTA/<c>.errada*.sh` roda antes da solução, e a conferência tem que recusá-la:
é a prova de que meia solução não fecha o chamado. O teste guarda e devolve o estado do aluno.
