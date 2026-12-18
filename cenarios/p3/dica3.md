**Dica 3: como resolver.** No `/tmp/plano.csv`, troque a coluna `regiao` de todas
as linhas de `sa-east-1` para `us-east-1` (sem mexer nas quantidades). Suba:
`make mc args="cp /tmp/plano.csv local/liga-lake/custos/plano.csv"` e confira:
`make conferir c=p3`.
