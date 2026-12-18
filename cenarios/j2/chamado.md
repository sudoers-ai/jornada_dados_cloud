# O bucket do lake está aberto para a internet

**De:** Marta, da Prevenção a Fraude

> Rodei uma varredura e o nosso bucket `liga-lake` está respondendo a quem
> **não tem credencial nenhuma**. Ou seja: qualquer pessoa na internet baixa os
> pedidos da Liga. Feche esse acesso anônimo agora — mas sem apagar o lake, que
> os times de dados usam o dia todo.

**Está resolvido quando:** o acesso anônimo ao bucket `liga-lake` está fechado
(sem credencial, ninguém lê) **e** o dado continua no lake para quem tem credencial.

## Como resolver

1. Veja a regra de acesso anônimo do bucket: `make mc args="anonymous get local/liga-lake"`
2. Feche o acesso público (o dado continua lá para as chaves com credencial).
3. Confira: `make conferir c=j2`
