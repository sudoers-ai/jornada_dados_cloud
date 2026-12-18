**Dica 3: como resolver.** Apague só o lixo:
`make mc args="rm --recursive --force local/liga-lake/bronze/tmp/"` e
`make mc args="rm --force local/liga-lake/bronze/debug.log"`. Não apague o `pedidos.parquet`.
Depois: `make conferir c=j3`.