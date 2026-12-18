# Quem só devia ler apagou um arquivo

**De:** Bianca, do Financeiro

> Socorro! O relatório de fechamento do mês sumiu do lake
> (\`relatorios/fechamento.csv\`). Ele estava lá ontem. A analista jura que só
> estava *consultando* os dados — ela usa a chave \`chave-leitura\`. Preciso do
> arquivo de volta e, principalmente, que isso não aconteça de novo: quem só lê
> não deveria conseguir apagar nada.

**Está resolvido quando:** o arquivo \`relatorios/fechamento.csv\` está de volta no
lake **e** a chave \`chave-leitura\` só consegue ler (a escrita e a exclusão são negadas).

## Como resolver

1. Veja o que a chave pode fazer hoje. A política dela ficou em \`chamados/j1_politica.json\`
   (acesso total — é esse o problema).
2. Restaure o arquivo: há uma cópia em \`.lixeira/fechamento.csv\`, dentro do mesmo bucket.
   `make mc args="cp local/liga-lake/.lixeira/fechamento.csv local/liga-lake/relatorios/fechamento.csv"`
3. Deixe a política só de leitura (apague as ações de escrita) e recrie a chave:
   \`make chave f=chamados/j1_politica.json\`
4. Confira: \`make conferir c=j1\`
