# Sua vez — storage e compute separados

Destruí o container do lab com `make compute-fora` e, quando ele voltou, a
consulta ainda respondeu: o dado nunca esteve dentro do compute. Ele mora no
object storage (o MinIO), que tem o seu próprio volume e continua de pé mesmo
sem nenhuma máquina de processamento ligada.

Isso separa duas contas: a de guardar o dado (barata, por GB/mês) e a de
processá-lo (cara, por hora de máquina). Posso desligar todo o compute no fim
do dia sem perder nada, e subir dois motores diferentes (DuckDB e pyarrow)
sobre o mesmo objeto, sem copiar o dado para cada um.
