# A fatura veio três vezes maior

**De:** Rafaela, da Controladoria

> Tomei um susto com a fatura da nuvem: novembro veio **US$ 214,80**, quase
> **3x** o que a gente orça todo mês (**US$ 70,80**). E o volume de dados não
> mudou. Preciso entender o que disparou o custo e trazer a conta de volta ao
> orçado. A fatura detalhada, linha por linha, está em `custos/fatura.csv`, no lake.

**Está resolvido quando:** a fatura `custos/fatura.csv`, somada aos preços da
planilha `precos/precos.csv` (região `us-east-1`), fecha com o orçado de
**US$ 70,80/mês** — sem o dado da Liga ser alterado.

## Como resolver

1. Baixe a fatura: `make mc args="cp local/liga-lake/custos/fatura.csv /tmp/fatura.csv"`.
2. Multiplique cada linha pela planilha `precos/precos.csv` (us-east-1) e veja
   qual serviço está fora de proporção com o volume de dados.
3. Corrija a quantidade dessa linha para o patamar normal e suba a fatura de
   volta: `make mc args="cp /tmp/fatura.csv local/liga-lake/custos/fatura.csv"`.
4. Confira: `make conferir c=p1`.
