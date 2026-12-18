# Ninguém deveria usar a chave de administrador no dia a dia

**De:** Marta, da Prevenção a Fraude

> Hoje **todo serviço nosso usa a chave de administrador** (`cloud-admin`), que
> pode tudo no lake. Se ela vaza, perdemos tudo — inclusive a pasta do RH
> (`rh/`), que ninguém de dados deveria ler. Quero menor privilégio **por papel**:
> uma chave só de **leitura** para o BI, e uma chave de **ingestão** que só
> escreve em `bronze/` e não enxerga o `rh/`. Cada uma faz o seu, e só o seu.

**Está resolvido quando:** existe a chave `chave-bi` (lê o lake, não escreve) e a
chave `chave-ingestao` (escreve em `bronze/`, não lê `rh/`), e o dado da Liga
continua intacto.

## O que entregar

1. Escreva duas políticas de acesso (padrão AWS/MinIO): uma só de leitura; outra
   com escrita restrita a `bronze/`.
2. Crie as duas chaves a partir delas
   (`make mc args="admin user svcacct add local cloud-admin --access-key ... --policy ..."`).
3. Confira: `make conferir c=s2`.
