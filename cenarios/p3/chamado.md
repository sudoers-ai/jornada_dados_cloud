# Mudaram o lake para o Brasil e a conta pesou

**De:** Rafael, de Operações

> Pra "reduzir latência", o time migrou todo o nosso uso da nuvem para a região
> do Brasil (`sa-east-1`). Só que a conta mensal pulou: antes, nos EUA
> (`us-east-1`), a gente pagava **US$ 90,40**. E o nosso trabalho é **batch**,
> roda de madrugada — latência aqui não muda nada pra ninguém. O plano de uso
> está em `custos/plano.csv`. Traz a conta de volta ao que era.

**Está resolvido quando:** o plano `custos/plano.csv` volta todo para
`us-east-1` e, aos preços de `precos/precos.csv`, fecha em **US$ 90,40/mês** (o
mesmo volume, na região mais barata).

## Como resolver

1. Baixe o plano: `make mc args="cp local/liga-lake/custos/plano.csv /tmp/plano.csv"`.
2. Compare os preços de `sa-east-1` e `us-east-1` na planilha `precos/precos.csv`.
3. Como o job é batch, troque a região de cada linha para `us-east-1` e suba o
   plano de volta: `make mc args="cp /tmp/plano.csv local/liga-lake/custos/plano.csv"`.
4. Confira: `make conferir c=p3`.
