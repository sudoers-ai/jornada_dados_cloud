**Dica 1: onde olhar.** O segredo não está nos pedidos (o `bronze/pedidos.parquet`),
e sim num arquivo de **configuração** que alguém subiu para o lake. Liste tudo
com `make mc args="ls --recursive local/liga-lake"` e procure por um arquivo de
ambiente (algo como um `.env`) fora da pasta `bronze/`.
