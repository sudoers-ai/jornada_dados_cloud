# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

Marque cada item só depois de ver a evidência. `make status` mostra onde você parou e
`make conferir e=N` confere a etapa `N`.

### 0) Ambiente
* [ ] **Windows:** segui o [guia do Windows](./windows.md) e estou no terminal do Ubuntu
* [ ] `make verificar` terminou com **Tudo certo**
* [ ] `make subir` terminou com **Tudo no ar**
* [ ] `make conferir e=0`: **Etapa 0 conferida**

### 1) Storage e compute separados
* [ ] `make lake-carregar` subiu o lake
* [ ] Vi os dois motores (`make ler-duckdb`, `make ler-pyarrow`)
* [ ] Vi o dado sobreviver ao `make compute-fora`
* [ ] Escrevi `trabalho/01_consulta.sql` e `trabalho/01_sua_vez.md`
* [ ] `make conferir e=1`: **Etapa 1 conferida**

### 2) Gerenciado, serverless ou cluster
* [ ] Rodei as três formas
* [ ] Preenchi `trabalho/02_tempo.csv`
* [ ] `make conferir e=2`: **Etapa 2 conferida**

### 3) De um provedor a outro
* [ ] Preenchi `trabalho/03_equivalencia.csv` (8 componentes)
* [ ] Escrevi `trabalho/03_sua_vez.md`
* [ ] `make conferir e=3`: **Etapa 3 conferida**

### 4) A conta
* [ ] Montei `trabalho/04_estimativa.csv` com os três cenários
* [ ] `make conferir e=4`: **Etapa 4 conferida**

### 5) Segurança básica
* [ ] Escrevi `trabalho/05_politica.json` só com leitura
* [ ] `make chave f=trabalho/05_politica.json`
* [ ] `make conferir e=5`: **Etapa 5 conferida**

### 6) A decisão
* [ ] Escrevi `trabalho/06_adr.md` a partir do modelo
* [ ] `make conferir e=6`: **Etapa 6 conferida**

### 7) Chamados do dia a dia
* [ ] `make cenarios` lista os chamados
* [ ] 🟢 Júnior: `make conferir c=j1`, `c=j2`, `c=j3`: resolvidos
* [ ] 🟡 Pleno: `make conferir c=p1`, `c=p2`, `c=p3`: resolvidos
* [ ] 🔴 Sênior: `make conferir c=s1`, `c=s2`, `c=s3`: resolvidos

### Ao fim de cada aula
* [ ] `make derruba` (para os containers e mantém o progresso)
