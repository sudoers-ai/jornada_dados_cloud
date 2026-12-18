# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo comando da disciplina começa com `make`. A lista completa: `make ajuda`.

## Ambiente

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, portas e memória antes de subir |
| `make subir` | sobe o MinIO e o lab e gera os dados da Liga |
| `make status` | onde eu parei? os serviços e o resumo de cada etapa |
| `make derruba` | para os containers, mantendo os dados e o seu trabalho |
| `make limpar` | apaga o object storage (o seu trabalho em `trabalho/` fica) |
| `make consertar` | recria os containers sem apagar os dados |
| `make logs s=minio` | segue os logs de um serviço |
| `make diagnostico` | junta tudo para mandar ao instrutor |
| `make mc args="ls local/liga-lake"` | roda o cliente `mc` |

## Trilha

| Comando | Etapa | O que faz |
|---|---|---|
| `make lake-carregar` | 1 | sobe os dados para o object storage |
| `make ler-duckdb` / `make ler-pyarrow` | 1 | lê o mesmo objeto com dois motores |
| `make compute-fora` | 1 | destrói e recria o compute; o dado continua |
| `make forma-gerenciado` / `make forma-serverless` / `make forma-cluster` | 2 | o mesmo job em três formas |
| `make chave f=trabalho/05_politica.json` | 5 | cria a chave de leitura da sua política |

## Provas

| Comando | O que faz |
|---|---|
| `make conferir e=N` | confere a etapa `N` (0 a 6), item por item |
| `make conferir` | confere todas as etapas |
| `make progresso` | o seu placar |
| `make gabarito e=N` | aplica a resposta pronta da etapa `N` |

## Chamados do dia a dia

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados |
| `make cenario c=j1` | abre o chamado `j1` |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos |

## Manutenção

| Comando | O que faz |
|---|---|
| `make testar-trilha` | aplica o gabarito do zero e confere tudo |
| `make testar-cenarios` | abre, reprova e desfaz cada chamado |
| `make testar-docs` | confere links e comandos citados (sem Docker) |
