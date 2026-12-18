# Sua vez — o que prende a Liga a um provedor

O que mais prende não é o object storage em si (S3, Blob e Cloud Storage falam
quase a mesma língua), e sim os serviços gerenciados ao redor: o formato e as
funções do data warehouse, a orquestração, a mensageria e os formatos
proprietários. Trocar de provedor custa reescrever esses pontos e pagar o
egress para mover os dados.

Para reduzir o lock-in, a Liga pode ficar em formatos abertos (Parquet/Iceberg),
isolar o código de provedor atrás de uma camada fina e preferir padrões
portáveis (SQL ANSI, S3 API) aos recursos exclusivos de um fornecedor.
