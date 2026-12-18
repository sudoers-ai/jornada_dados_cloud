# 🔗 Integração com os outros repositórios (opcional)

> ⬅️ [README principal](../README.md)

Este repositório é **autocontido**: roda sozinho, sem depender de nenhum outro.

Mesmo assim, ele conversa com o resto da Jornada pela ideia comum da **Liga Sudoers**
(o e-commerce que entrega em SP, MG e RJ):

- o object storage e os containers aqui são a mesma base de
  [`jornada_dados_ds_cloud`](https://github.com/sudoers-ai/jornada_dados_ds_cloud), com roteiros diferentes;
- o data lake em object storage é o mesmo padrão que o
  [`jornada_dados`](https://github.com/sudoers-ai/jornada_dados) usa para o Delta Lake;
- o modelo de ADR vem do `system_design_banco`.

Nada disso é necessário para fazer esta disciplina: é só o mapa de como as peças se encaixam.
