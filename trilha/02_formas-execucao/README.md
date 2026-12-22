# 2️⃣ Gerenciado, serverless ou cluster

> ⬅️ [README principal](../../README.md) · Etapa 2 de 6

| | |
|---|---|
| **Você constrói** | a tabela de tempo ocioso × tempo de uso das três formas de execução |
| **A prova** | a tabela é coerente: ocioso alto no gerenciado, zero no serverless, várias máquinas no cluster |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

O MESMO job pode rodar de três formas, e a diferença vai direto para a conta:

| Forma | Ciclo de vida | Você paga |
|---|---|---|
| **Gerenciado** | um serviço **sempre ligado** (ex.: um data warehouse de prontidão) | o tempo ligado, 24 h, use ou não |
| **Serverless** | uma **função** que liga só para o job e desliga | só o tempo de uso |
| **Cluster** | **várias máquinas** sobem juntas para o job e caem no fim | máquina × tempo ligado |

Rode o mesmo job nas três formas (containers locais que imitam a nuvem):

<!-- rodar: shell -->
```bash
make forma-gerenciado    # usa o lab, que já está de pé (sempre ligado)
make forma-serverless    # sobe um container só para o job e o descarta
make forma-cluster       # sobe cópias efêmeras (um cluster sob demanda)
```

Repare no ciclo de vida de cada uma. O que muda não é o resultado do job (é o mesmo
faturamento), e sim **quanto tempo de máquina** cada forma consome.

## ▶️ Passo a passo

O cenário é fixo: **o job de fechamento roda 1 vez por dia e usa a CPU por 20 minutos.**
Observe uma **janela de 24 h (1440 min)**.

Monte a tabela em **`trabalho/02_tempo.csv`**, uma linha por forma, com as colunas:

```text
forma,replicas,janela_min,uso_min,ocioso_min,cobranca
```

- **janela_min**: quanto tempo a forma fica ligada na observação (o gerenciado fica as 1440; o serverless e o cluster, só os 20 min do job).
- **uso_min**: o tempo de CPU do job (20).
- **ocioso_min**: `janela_min - uso_min`.
- **replicas**: quantas máquinas sobem (o cluster usa mais de uma).
- **cobranca**: em uma frase, como cada forma cobra.

## ✔️ Confira a etapa 2

<!-- rodar: shell -->
```bash
make conferir e=2
```

A conferência não olha os segundos exatos (que mudam de máquina para máquina): ela
olha a **estrutura** e a **coerência** da tabela — o ocioso fecha com janela menos uso,
o gerenciado fica muito ocioso, o serverless fica a zero e o cluster usa mais de uma máquina.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Rodei as três formas e vi o ciclo de vida de cada uma
* [ ] Preenchi `trabalho/02_tempo.csv`
* [ ] `make conferir e=2` termina com **Etapa 2 conferida**

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Cloud Computing  A Revolução da Infraestrutura como Serviço](https://www.youtube.com/shorts/4_xWeCiYYB0) — corte rápido
<!-- videos:fim -->

---

# ➡️ Continue em [trilha/03_provedores/README.md](../03_provedores/README.md)
