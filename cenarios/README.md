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

| | O chamado | Quem pediu |
|---|---|---|
| `j1` | "Quem só devia ler apagou um arquivo" | Rafaela, da Controladoria |
| `j2` | "O bucket do lake está aberto para a internet" | Marta, da Prevenção a Fraude |
| `j3` | "O lake encheu de arquivos de teste" | Diego, da Engenharia de Dados |

## Os três do Pleno (entrega 2)

O pedido traz só o sintoma; a causa fica escondida. Os de custo (`p1`, `p3`) usam a planilha
`precos/precos.csv` (com data e fonte), então a conta fecha igual em qualquer máquina.

| | O chamado | Quem pediu |
|---|---|---|
| `p1` | "A fatura veio três vezes maior" | Rafaela, da Controladoria |
| `p2` | "A nossa senha está exposta em algum lugar do lake" | Marta, da Prevenção a Fraude |
| `p3` | "Mudaram o lake para o Brasil e a conta pesou" | Paulo, da Logística |

## Os três do Sênior (entrega 2)

O pedido diz o que precisa acontecer; o como é decisão do aluno.

| | O chamado | Quem pediu |
|---|---|---|
| `s1` | "E se tivermos que trocar de provedor?" | Mariana, da Plataforma de Dados |
| `s2` | "Ninguém deveria usar a chave de administrador no dia a dia" | Marta, da Prevenção a Fraude |
| `s3` | "Provem que conseguimos reerguer o lake em outra região" | Mariana, da Plataforma de Dados |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.sh (a solução) e confere que passa
```

Com `s=PASTA`, cada `PASTA/<c>.errada*.sh` roda antes da solução, e a conferência tem que recusá-la:
é a prova de que meia solução não fecha o chamado. O teste guarda e devolve o estado do aluno.
