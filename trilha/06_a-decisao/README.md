# 6️⃣ A decisão

> ⬅️ [README principal](../../README.md) · Etapa 6 de 6

| | |
|---|---|
| **Você constrói** | o ADR da arquitetura escolhida para a Liga |
| **A prova** | o ADR tem as seções de um ADR e atende escala, custo e localização |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Tudo o que você viu — storage separado do compute, as formas de execução, a conta, a
segurança — vira **uma decisão**. Um **ADR** (Architecture Decision Record) registra, em
uma página, o contexto, as alternativas, a decisão e as consequências. É o que a Liga
guarda para lembrar **por que** escolheu o que escolheu.

## ▶️ Passo a passo

Parta do modelo [`templates/adr.md`](../../templates/adr.md) (reaproveitado do
`system_design_banco`) e escreva **`trabalho/06_adr.md`**: a arquitetura de nuvem que
você recomenda para a Liga sair do servidor da sala ao lado.

O ADR precisa ter as seções de sempre — **Contexto**, **Alternativas consideradas**,
**Decisão** e **Consequências** — e a decisão tem que atender os três requisitos da Liga:

- **escala:** aguentar o pico do fechamento do mês;
- **custo:** não pagar máquina parada (lembre da etapa 4);
- **localização:** os dados nascem em SP, MG e RJ (lembre da região da etapa 4).

Troque cada `(preencha)` do modelo pela decisão da Liga. Um bom ADR cabe numa página.

## ✔️ Confira a etapa 6

<!-- rodar: shell -->
```bash
make conferir e=6
```

A conferência checa que o ADR não está mais no modelo, tem as quatro seções e trata dos
três requisitos (escala, custo e localização). O **conteúdo da decisão é seu** — o
professor avalia a qualidade.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi `trabalho/06_adr.md` a partir do modelo
* [ ] O ADR trata de escala, custo e localização
* [ ] `make conferir e=6` termina com **Etapa 6 conferida**
* [ ] `make status` mostra a trilha concluída

---

# ➡️ Agora os chamados do dia a dia: [`make cenarios`](../../cenarios/README.md)
