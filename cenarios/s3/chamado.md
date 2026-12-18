# Provem que conseguimos reerguer o lake em outra região

**De:** Mariana, da Plataforma de Dados

> Simulação de desastre: e se a região do nosso lake cair? A diretoria quer a
> **prova** de que a gente consegue reerguer o lake em **outra região** sem perder
> dado. Replique o lake para um segundo destino (chame de `liga-lake-dr`, a "outra
> região") e mostre que o dado chegou **idêntico** — mesma contagem e mesmo
> conteúdo. E, óbvio, sem derrubar o lake atual, que todo mundo usa.

**Está resolvido quando:** existe o bucket `liga-lake-dr` com
`bronze/pedidos.parquet` **idêntico** ao original (os 20.000 pedidos, byte a byte),
e o lake original `liga-lake` continua intacto.

## O que entregar

1. Crie o destino: `make mc args="mb --ignore-existing local/liga-lake-dr"`.
2. Replique o dado (copie, não mova):
   `make mc args="cp local/liga-lake/bronze/pedidos.parquet local/liga-lake-dr/bronze/pedidos.parquet"`.
3. Confira: `make conferir c=s3`.
