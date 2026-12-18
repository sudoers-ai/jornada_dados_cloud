-- Faturamento e número de pedidos ENTREGUES por UF, lendo direto do object storage.
-- O compute (DuckDB) é separado do storage (o objeto no MinIO/S3).
SELECT uf,
       count(*)                     AS pedidos,
       round(sum(valor_total), 2)   AS faturamento
FROM read_parquet('s3://liga-lake/bronze/pedidos.parquet')
WHERE status = 'entregue'
GROUP BY uf
ORDER BY uf;
