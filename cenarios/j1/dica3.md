**Dica 3: como resolver.**
1. Restaure: `make mc args="cp local/liga-lake/.lixeira/fechamento.csv local/liga-lake/relatorios/fechamento.csv"`
2. Troque o \`Action\` da política por \`["s3:GetObject","s3:GetBucketLocation","s3:ListBucket"]\` em \`chamados/j1_politica.json\`.
3. Recrie a chave só de leitura: \`make chave f=chamados/j1_politica.json\`
4. \`make conferir c=j1\`