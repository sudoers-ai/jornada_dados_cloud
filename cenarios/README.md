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
* **🟡 Pleno (`p1`–`p3`):** o pedido traz só o sintoma; a causa fica escondida. *(entrega 2, ainda não construído.)*
* **🔴 Sênior (`s1`–`s3`):** o pedido diz o que precisa acontecer, e o como é decisão do aluno. *(entrega 2.)*

## As regras

* **Nenhum atalho resolve.** O defeito vive numa peça nova (um prefixo ou uma chave de acesso que o
  chamado cria), que nem o `make gabarito` nem o `make lake-carregar` consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **Sem estragar o resto:** a conferência também checa que o dado de verdade continua intacto.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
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

## Pleno e Sênior

Ficam para a **entrega 2** (outro executor). As pastas `p1`–`p3` e `s1`–`s3` entram aqui, no mesmo
formato. Enquanto não existem, o `make cenarios` mostra "(ainda não chegaram)".

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.sh (a solução) e confere que passa
```

Com `s=PASTA`, cada `PASTA/<c>.errada*.sh` roda antes da solução, e a conferência tem que recusá-la:
é a prova de que meia solução não fecha o chamado. O teste guarda e devolve o estado do aluno.
