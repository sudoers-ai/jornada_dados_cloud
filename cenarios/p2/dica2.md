**Dica 2: o que está errado.** O arquivo `config/app_prod.env` tem a linha
`AWS_SECRET_ACCESS_KEY=` com a senha **em texto puro**. Guardar segredo no lake é
o problema: o lake é lido por muita gente. O certo é a aplicação pegar o segredo
de um **gerenciador de segredos** em tempo de execução, nunca de um arquivo no
armazenamento.
