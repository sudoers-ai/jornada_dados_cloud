# A nossa senha está exposta em algum lugar do lake

**De:** Marta, da Prevenção a Fraude

> A varredura de hoje acusou a **senha do object storage em texto puro** dentro
> do próprio lake `liga-lake` — qualquer um com acesso de leitura ao lake leva a
> credencial junto. Acha onde está e tira de lá. Segredo não se guarda no lake:
> ele vem do gerenciador de segredos em tempo de execução. Não encoste nos
> pedidos.

**Está resolvido quando:** nenhum objeto do lake `liga-lake` guarda a senha em
texto puro, e o dado da Liga continua intacto.

## Como resolver

1. Liste o que há no lake: `make mc args="ls --recursive local/liga-lake"`.
2. Ache o arquivo de configuração que traz a senha e tire o segredo dali (ou
   remova o arquivo): segredo não mora no lake.
3. Confira: `make conferir c=p2`.
