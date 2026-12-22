# 4️⃣ A conta

> ⬅️ [README principal](../../README.md) · Etapa 4 de 6

| | |
|---|---|
| **Você constrói** | a estimativa de custo mensal de três cenários de volume e região |
| **A prova** | a conta fecha com a planilha de preços do repositório |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

"Vai para a nuvem" sem conta é cheque em branco. Preço de nuvem muda toda hora, então a
estimativa precisa de uma **fonte datada**. Aqui a fonte é a planilha do repositório:
[`precos/precos.csv`](../../precos/precos.csv), com o preço, a **data** e a **fonte** de
cada linha. Assim a sua conta dá o mesmo número em qualquer máquina — e o professor
consegue conferir.

> O aluno **não precisa de conta nem de cartão**. A nuvem de verdade entra só como
> demonstração do professor. A conta aqui usa a planilha, não a nuvem.

## ▶️ Passo a passo

Os três cenários estão em [`precos/cenarios.csv`](../../precos/cenarios.csv): `pequeno`,
`medio_brasil` e `grande`, cada um com volume de armazenamento, egress, horas de compute,
requisições e a **região**.

A conta de cada cenário é:

```text
custo = armazenamento_gb × preço(armazenamento, região)
      + egress_gb        × preço(egress, região)
      + compute_horas    × preço(compute, região)
      + requisicoes_milhares × preço(requisições, região)
```

Pegue cada preço na `precos/precos.csv`, **na região do cenário**, e monte
**`trabalho/04_estimativa.csv`** com as colunas `cenario,custo_mensal_usd` (uma linha por cenário).

> 💡 Dica: a região muda o preço. O `medio_brasil` usa `sa-east-1`, que é mais caro que
> `us-east-1`. Isso é parte da decisão de localização (etapa 6).

## ✔️ Confira a etapa 4

<!-- rodar: shell -->
```bash
make conferir e=4
```

A conferência refaz a conta a partir da mesma planilha e compara com a sua (com 1% de
folga para arredondamento).

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li a planilha `precos/precos.csv` e os cenários
* [ ] Montei `trabalho/04_estimativa.csv` com os três cenários
* [ ] `make conferir e=4` termina com **Etapa 4 conferida**

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [DBRE com PostgreSQL | Aula 63 – Banco na nuvem e FinOps: latência e custo](https://www.youtube.com/watch?v=Cda9bu9hlSM)
<!-- videos:fim -->

---

# ➡️ Continue em [trilha/05_seguranca/README.md](../05_seguranca/README.md)
