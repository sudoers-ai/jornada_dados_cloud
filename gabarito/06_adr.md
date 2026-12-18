# ADR-001 — Levar o data lake da Liga para object storage com compute sob demanda

| | |
|---|---|
| **Estado** | aceito |
| **Data** | 2026-11-30 |
| **Equipe / autores** | Engenharia de Dados da Liga Sudoers |
| **Requisitos relacionados** | escala (picos de carga), custo (orçamento enxuto), localização (dados em SP, MG e RJ) |

## Resumo para o negócio

A Liga vai sair do servidor da sala ao lado. Os pedidos passam a ficar num
armazenamento de objetos (como o S3), e o processamento é ligado só quando
precisa. Assim a Liga paga pouco para guardar o histórico e só paga máquina
quando roda um trabalho.

## Contexto

Hoje tudo roda numa máquina única, que fica ligada 24h e não aguenta picos de
fechamento. Precisamos de uma arquitetura que cresça nos picos (escala), não
gaste com máquina parada (custo) e respeite a região onde os dados nascem
(localização), já que a operação é em SP, MG e RJ.

## Alternativas consideradas

| Alternativa | Benefícios | Custos | Riscos |
|---|---|---|---|
| A. Manter o servidor único na sala | nada muda | máquina parada o dia todo; não escala | fim de mês derruba o fechamento |
| B. Banco gerenciado sempre ligado | simples de operar | paga 24h mesmo ocioso | caro para o volume que cresce |
| C. Object storage + compute sob demanda | storage barato; escala no pico; dois motores sobre o mesmo dado | exige disciplina de arquitetura | lock-in se usar recursos exclusivos de um provedor |

## Decisão

Vamos guardar os pedidos em object storage (bronze em Parquet) e processar com
compute efêmero: serverless para jobs curtos e cluster sob demanda para o
fechamento. Nada de máquina ligada à toa.

## Justificativa

- **Escala:** o cluster sobe várias máquinas só no pico do fechamento e cai depois.
- **Custo:** o storage custa por GB/mês; o compute, só pelo tempo de uso. A conta
  da etapa 4 mostra a diferença entre pagar 24h e pagar 20 minutos por dia.
- **Localização:** escolhemos uma região no Brasil (sa-east-1) para os dados de
  SP, MG e RJ, reduzindo latência e atendendo à residência dos dados.

## Consequências

* **Fica melhor:** custo cai, escala no pico, o dado sobrevive ao compute.
* **Fica pior / custa:** mais peças para orquestrar; a equipe precisa aprender IAM e FinOps.
* **Riscos e tratamento:** o lock-in é tratado com formatos abertos (Parquet/Iceberg)
  e uma camada fina isolando o código de provedor.

## Condições de revisão

Rever se o volume passar de 50 TB, se o egress mensal passar de US$ 500, ou se
a operação abrir filial fora do Brasil (nova região).
