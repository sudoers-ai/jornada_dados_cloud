# ❓ FAQ

> ⬅️ [README principal](../README.md)

**O navegador não abre o console em localhost:9122.**
`make status`. Se a bolinha do `minio` não estiver verde, `make subir`. Porta ocupada?
O `make verificar` diz qual linha do `.env` trocar.

**`make conferir e=1` diz que o data lake está vazio.**
Rode `make lake-carregar` (a etapa 1 sobe os dados para o object storage).

**A minha consulta da etapa 1 não roda.**
Ela precisa ler de `s3://liga-lake/bronze/pedidos.parquet` com `read_parquet(...)` e
devolver `uf`, `pedidos`, `faturamento`, só dos pedidos `entregue`.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

**`make conferir e=5` diz que a chave conseguiu escrever.**
A sua política está permissiva demais. Deixe só `s3:GetObject`, `s3:GetBucketLocation` e
`s3:ListBucket`, sem nenhuma ação de escrita, e rode `make chave f=trabalho/05_politica.json` de novo.

**Mexi demais e quero recomeçar.**
`make limpar` apaga o object storage (o seu `trabalho/` continua). Depois `make subir`.

**Perdi o progresso de um chamado.**
O estado fica em `.cenarios.json`. `make cenarios` mostra o que está aberto e resolvido.

Mais ajuda: `make diagnostico` e mande a saída ao instrutor.
