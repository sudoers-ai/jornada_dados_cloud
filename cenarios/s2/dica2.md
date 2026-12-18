**Dica 2: o que cada chave pode.**
- `chave-bi` (só leitura): `Action` com `s3:GetObject`, `s3:ListBucket` e
  `s3:GetBucketLocation`, e **nada** de escrita.
- `chave-ingestao` (escreve em bronze/): `Action` com `s3:PutObject` (e
  `s3:GetObject`) só no `Resource` `arn:aws:s3:::liga-lake/bronze/*`. Como a
  política só permite `bronze/`, ler `rh/` é negado por padrão.
