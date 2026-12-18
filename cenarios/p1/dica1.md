**Dica 1: onde olhar.** A fatura detalhada está em `custos/fatura.csv`. Baixe
com `make mc args="cp local/liga-lake/custos/fatura.csv /tmp/fatura.csv"` e, para
cada linha, multiplique a quantidade pelo preço da planilha `precos/precos.csv`
na região `us-east-1`. A conta tem quatro parcelas: armazenamento, egress (saída
de dados), compute e requisições.
