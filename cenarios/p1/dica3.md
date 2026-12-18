**Dica 3: como resolver.**
1. No `/tmp/fatura.csv`, troque a linha `egress_gb` de `1700` para `100`.
2. Suba a fatura corrigida:
   `make mc args="cp /tmp/fatura.csv local/liga-lake/custos/fatura.csv"`.
3. A conta volta para US$ 70,80/mês. Confira: `make conferir c=p1`.
