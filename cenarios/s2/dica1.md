**Dica 1: onde olhar.** A prova vai testar duas chaves pelo nome: `chave-bi` e
`chave-ingestao`. Elas ainda não existem — só o `cloud-admin`. Você cria uma
chave de serviço no MinIO com `make mc args="admin user svcacct add local
cloud-admin --access-key NOME --secret-key SENHA --policy POLITICA.json"`, onde a política é um
JSON no padrão AWS (`Version`, `Statement`), igual ao da etapa 5.
