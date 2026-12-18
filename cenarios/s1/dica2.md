**Dica 2: o que está errado.** A tabela analítica (data warehouse) está no
**formato interno do Redshift**, proprietário: se trocar de provedor, esse dado
não vem junto sem reexportar tudo. O storage e o Spark já são portáveis (S3/Parquet
têm equivalente em todo lugar). O que falta é guardar a tabela num **formato
aberto** — Iceberg, Delta, Hudi ou Parquet — que os três provedores leem.
