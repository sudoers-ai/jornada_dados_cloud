**Dica 3: como resolver.** Apague só o lixo:
`mc rm --recursive --force local/liga-lake/bronze/tmp/` e
`mc rm --force local/liga-lake/bronze/debug.log`. Não apague o `pedidos.parquet`.
Depois: `make conferir c=j3`.