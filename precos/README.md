# 💲 Planilha de preços (uso do laboratório)

> ⬅️ [README principal](../README.md)

A estimativa de custo da etapa 4 usa **esta** planilha, que fica no repositório.
Assim a conta fecha igual em qualquer máquina, sem consultar nenhuma nuvem.

## Arquivos

| Arquivo | O que tem |
|---|---|
| [`precos.csv`](./precos.csv) | o preço de cada serviço por região, com a **data** e a **fonte** de cada linha |
| [`cenarios.csv`](./cenarios.csv) | os três cenários de volume e região a estimar |

## Importante

- **Os preços são ilustrativos**, escolhidos para a aula: não são uma cotação real
  nem valem como proposta comercial. Preço de nuvem muda toda hora — por isso cada
  linha leva data e fonte, e o repositório é a fonte da verdade da conferência.
- A conta de cada cenário é:
  `armazenamento_gb × preço(armazenamento) + egress_gb × preço(egress) + compute_horas × preço(compute) + requisicoes_milhares × preço(requisições)`,
  tudo na região do cenário.
- A nuvem de verdade entra só como **demonstração do professor**: o aluno não precisa
  de conta nem de cartão.
