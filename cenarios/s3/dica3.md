**Dica 3: como entregar.**
1. `make mc args="mb --ignore-existing local/liga-lake-dr"`.
2. `make mc args="cp local/liga-lake/bronze/pedidos.parquet local/liga-lake-dr/bronze/pedidos.parquet"`.
3. `make conferir c=s3`. A prova confere a contagem (20.000) e o tamanho byte a
   byte, e que o original continua lá.
