# O lake encheu de arquivos de teste

**De:** Diego, da Engenharia de Dados

> Alguém rodou um job de teste apontando para a pasta \`bronze/\` do lake e
> deixou um monte de lixo lá: \`bronze/tmp/a.tmp\`, \`bronze/tmp/b.tmp\` e
> \`bronze/debug.log\`. O time de BI está confuso, sem saber qual arquivo é o
> bom. Limpe a pasta — mas sem encostar nos pedidos de verdade
> (\`bronze/pedidos.parquet\`).

**Está resolvido quando:** a pasta \`bronze/\` tem só o \`pedidos.parquet\`, e os
20.000 pedidos continuam intactos.

## Como resolver

1. Liste o que está em `bronze/`: `make mc args="ls --recursive local/liga-lake/bronze/"`
2. Apague só os arquivos de teste (o \`tmp/\` e o \`debug.log\`).
3. Confira: \`make conferir c=j3\`
