**Dica 3: como entregar.** Crie `bi.json` (leitura) e `ingestao.json` (escrita só
em `bronze/*`), e rode duas vezes:
`make mc args="admin user svcacct add local cloud-admin --access-key chave-bi --secret-key chave-bi-senha-123 --policy bi.json"`
e o mesmo para `chave-ingestao` com `ingestao.json`. Depois: `make conferir c=s2`.
