**Dica 3: como entregar.**
1. Edite `arquitetura/stack.csv`: na linha do data warehouse, troque o formato
   proprietário por, por exemplo, `Apache Iceberg`.
2. Escreva `arquitetura/plano_saida.md`: para cada componente (object storage,
   data warehouse, processamento), diga o equivalente na **AWS, na Azure e no
   Google Cloud**, e explique que o formato aberto garante a **portabilidade**.
3. Suba os dois (`make mc args="cp ..."`) e rode `make conferir c=s1`.
