# 1️⃣ Storage e compute separados

> ⬅️ [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Você constrói** | o data lake no object storage e uma consulta que o lê |
| **A prova** | o compute é destruído e o dado continua lá; dois motores leem o mesmo objeto |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

No servidor da sala ao lado, o dado e o programa que o lê moram na **mesma** máquina:
desligou a máquina, perdeu os dois. Na nuvem, a primeira decisão é **separar**: o dado
fica num **armazenamento de objetos** (S3, aqui o MinIO), barato e sempre de pé; o
**compute** (quem processa) sobe só quando precisa e pode ser destruído sem dó.

Isso tem três efeitos que você vai ver com os próprios olhos:

1. **O dado sobrevive ao compute.** Destruir o container de processamento não apaga o lake.
2. **Vários motores, um dado só.** DuckDB e pyarrow leem o MESMO objeto, sem copiar.
3. **Duas contas separadas.** Guardar (por GB/mês) é uma conta; processar (por hora) é outra.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Engenharia de Dados  Domine o Armazenamento Distribuído!](https://www.youtube.com/shorts/Mih933R15Qc) — corte rápido
- [02 - DataLake - Sudoers](https://www.youtube.com/watch?v=QnKoXtrKfgs)
- [Zonas Data Lake](https://www.youtube.com/watch?v=LepiBOeFaIk)
- [Aula 17 -  Data Lake vs  DW vs Lake House](https://www.youtube.com/watch?v=fypYvwFgwNQ)
- [Aula 12 - Formatos de Arquivos (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA)
<!-- videos:fim -->

## ▶️ Passo a passo

### 1. Suba os dados da Liga para o object storage

O `make subir` já gerou `dados/pedidos.parquet` **dentro** do lab (o compute). Agora leve
esse arquivo para o **storage** (o bucket `liga-lake`):

<!-- rodar: shell -->
```bash
make lake-carregar
```

```text
✅ data lake carregado: s3://liga-lake/bronze/pedidos.parquet  (20.000 pedidos)
```

### 2. Leia o mesmo objeto com dois motores

<!-- rodar: shell -->
```bash
make ler-duckdb     # motor 1
make ler-pyarrow    # motor 2, lendo o MESMO objeto
```

Os dois leem direto do object storage e dão o mesmo resultado: o dado não está preso a
nenhum motor.

### 3. Destrua o compute e veja o dado continuar lá

<!-- rodar: shell -->
```bash
make compute-fora   # apaga e recria o container do lab (o compute)
make ler-duckdb     # o dado continua no storage
```

O container foi destruído e recriado do zero. O lake não se mexeu.

### 4. Escreva a sua consulta

Crie o arquivo **`trabalho/01_consulta.sql`** com uma consulta DuckDB que leia
`s3://liga-lake/bronze/pedidos.parquet` e devolva, **só dos pedidos entregues**,
três colunas: `uf`, `pedidos` (quantos) e `faturamento` (soma de `valor_total`), uma
linha por UF, em ordem de UF.

> 💡 Leia um objeto do lake no DuckDB com `read_parquet('s3://liga-lake/bronze/pedidos.parquet')`.

## ✍️ Sua vez

Crie **`trabalho/01_sua_vez.md`** e responda, com as suas palavras: **por que o dado
sobreviveu quando você destruiu o compute com `make compute-fora`?** O que isso muda na
conta da Liga?

<!-- teste: make conferir e=1 -->
## ✔️ Confira a etapa 1

<!-- rodar: shell -->
```bash
make conferir e=1
```

```text
Conferindo a etapa 1 - Storage e compute separados (trilha/01_storage-compute/README.md)

  ✅ o dado está no object storage: s3://liga-lake/bronze/pedidos.parquet
  ✅ dois motores leem o mesmo objeto e veem o mesmo: 20.000 linhas (DuckDB e pyarrow)
  ✅ a sua consulta bate com a referência: 3 UFs, ... pedidos entregues
  ✅ 'Sua vez' respondida em trabalho/01_sua_vez.md

✅ Etapa 1 conferida. Roteiro seguinte: trilha/02_formas-execucao/README.md
```

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make lake-carregar` subiu o lake
* [ ] Vi os dois motores lendo o mesmo objeto
* [ ] Vi o dado sobreviver ao `make compute-fora`
* [ ] Escrevi `trabalho/01_consulta.sql` e a parte **Sua vez**
* [ ] `make conferir e=1` termina com **Etapa 1 conferida**

---

# ➡️ Continue em [trilha/02_formas-execucao/README.md](../02_formas-execucao/README.md)
