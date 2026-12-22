# 5️⃣ Segurança básica

> ⬅️ [README principal](../../README.md) · Etapa 5 de 6

| | |
|---|---|
| **Você constrói** | uma política de **menor privilégio** e uma chave de leitura |
| **A prova** | a chave de leitura lê o lake, mas **não** consegue escrever |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Na nuvem, cada chave de acesso deveria poder fazer só o necessário — **menor privilégio**.
Uma chave que só vai ler relatórios não precisa (e não deve) poder apagar o lake. E as
credenciais não ficam espalhadas no código: ficam num arquivo fora do git (a sua pasta
`trabalho/`), como um segredo.

## ▶️ Passo a passo

### 1. Escreva a política de leitura

Crie **`trabalho/05_politica.json`**, uma política de acesso no padrão AWS/MinIO que
permita **só leitura** no bucket `liga-lake`: as ações `s3:GetObject`,
`s3:GetBucketLocation` e `s3:ListBucket`, e nada de escrita.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:GetBucketLocation", "s3:ListBucket"],
      "Resource": ["arn:aws:s3:::liga-lake", "arn:aws:s3:::liga-lake/*"] }
  ]
}
```

### 2. Crie a chave a partir da sua política

<!-- rodar: shell -->
```bash
make chave f=trabalho/05_politica.json
```

Isso cria uma chave de acesso com **essa** política e guarda as credenciais em
`trabalho/05_chave.json` (fora do git).

## ✔️ Confira a etapa 5

<!-- rodar: shell -->
```bash
make conferir e=5
```

```text
  ✅ a chave de leitura LÊ o lake (get_object em bronze/pedidos.parquet)
  ✅ a escrita foi NEGADA (AccessDenied): a chave respeita o menor privilégio
```

A conferência usa a sua chave para **ler** (tem que funcionar) e para **escrever** (tem
que ser negado). Se a sua política deixar escrever, a prova reprova.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi `trabalho/05_politica.json` só com ações de leitura
* [ ] Criei a chave com `make chave f=trabalho/05_politica.json`
* [ ] `make conferir e=5` termina com **Etapa 5 conferida**

---

# ➡️ Continue em [trilha/06_a-decisao/README.md](../06_a-decisao/README.md)
