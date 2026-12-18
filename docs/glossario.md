# 📖 Glossário

> ⬅️ [README principal](../README.md)

| Termo | Em português claro |
|---|---|
| **Object storage** | armazenamento que guarda arquivos como "objetos" num bucket, acessados por uma API (S3). Barato e quase infinito. |
| **Bucket** | a "pasta raiz" do object storage. Aqui, `liga-lake`. |
| **Compute** | quem processa o dado (um container, uma função, um cluster). Separado do storage. |
| **Data lake** | o object storage usado para guardar dados brutos e tratados, em camadas (bronze, prata, ouro). |
| **Gerenciado** | um serviço que o provedor mantém de pé para você. Cobra pelo tempo ligado. |
| **Serverless** | você não cuida de servidor: a função sobe sob demanda e some. Cobra por uso. |
| **Cluster** | várias máquinas trabalhando juntas num job. |
| **Egress** | o custo de **tirar** dados da nuvem (mover para fora). |
| **FinOps** | a prática de controlar e prever o custo da nuvem. |
| **Região / zona** | onde fica o datacenter. Muda preço, latência e a residência do dado. |
| **Menor privilégio** | dar a cada chave só o acesso que ela precisa (ler, não escrever). |
| **IAM / política** | as regras de quem pode fazer o quê, num documento (Version, Statement). |
| **Lock-in** | ficar preso a um provedor por usar recursos exclusivos dele. |
| **ADR** | Architecture Decision Record: registro de uma decisão de arquitetura. |
| **Parquet** | formato de arquivo colunar, aberto, usado no lake. |
