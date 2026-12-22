# 3️⃣ De um provedor a outro

> ⬅️ [README principal](../../README.md) · Etapa 3 de 6

| | |
|---|---|
| **Você constrói** | a tabela de equivalência de serviços entre AWS, Azure e Google Cloud |
| **A prova** | cada componente da Liga tem correspondente nos três provedores |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

A Liga não vai se casar com um provedor sem saber o que existe do outro lado. Quase
tudo que você usa numa nuvem tem um equivalente nas outras — com outro nome. Saber o
mapa é o primeiro passo para não ficar **preso** a um fornecedor (lock-in).

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Cloud-Hybrid é o novo normal](https://www.youtube.com/shorts/wAEfPiUsmBk) — corte rápido
- [04 - Falando sobre Cloud - Sudoers](https://www.youtube.com/watch?v=KUecjxoa4AQ)
- [Aula 10 - Uso da Cloud](https://www.youtube.com/watch?v=jYb3bO_-6sA)
<!-- videos:fim -->

## ▶️ Passo a passo

Monte **`trabalho/03_equivalencia.csv`** com as colunas `componente,aws,azure,gcp` e uma
linha para cada componente da Liga abaixo. Em cada coluna, o serviço daquele provedor.

| componente | o que é na Liga |
|---|---|
| `object storage` | onde o data lake mora |
| `data warehouse` | o armazém de consultas analíticas |
| `processamento spark/batch` | o motor de processamento pesado |
| `orquestracao` | quem agenda e encadeia os jobs |
| `mensageria/streaming` | os eventos em tempo real |
| `banco relacional gerenciado` | o banco transacional como serviço |
| `funcao serverless` | a função sob demanda |
| `gestao de segredos` | o cofre de senhas e chaves |

> 💡 Ex.: o `object storage` é **Amazon S3** na AWS, **Azure Blob Storage** na Azure e
> **Google Cloud Storage** no Google Cloud.

## ✍️ Sua vez

Crie **`trabalho/03_sua_vez.md`** e responda: **o que mais prende a Liga a um provedor
(lock-in)?** O object storage? O data warehouse? Os formatos? O que dá para fazer para
reduzir esse risco?

## ✔️ Confira a etapa 3

<!-- rodar: shell -->
```bash
make conferir e=3
```

A conferência verifica que cada componente tem o serviço certo nos três provedores.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Preenchi `trabalho/03_equivalencia.csv` com os 8 componentes
* [ ] Escrevi a parte **Sua vez**
* [ ] `make conferir e=3` termina com **Etapa 3 conferida**

---

# ➡️ Continue em [trilha/04_a-conta/README.md](../04_a-conta/README.md)
