# ☁️ Liga Sudoers — Fundamentos de cloud e decisões de arquitetura

> 🗺️ **Na Jornada, este curso é «O servidor da sala ao lado».** Você decide a arquitetura de nuvem da empresa: separa storage de compute, faz a conta, tranca o acesso e defende a escolha.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_cloud) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. A Liga Sudoers (o e-commerce que entrega em SP, MG e RJ)
> vai sair do servidor da sala ao lado. **O que vai para a nuvem, em que serviço e quanto custa?**
>
> Este repositório é **autocontido**: não depende de nenhum outro, nem de conta, cartão ou
> nuvem de verdade. Você só precisa de Docker e `make`.

Você entra como engenheiro de dados e precisa decidir a arquitetura de nuvem da Liga. No
caminho, monta um data lake num **object storage** (como o S3), separa storage de compute,
compara formas de execução e provedores, faz a **conta**, tranca o acesso e fecha num **ADR**.

A nuvem de verdade não entra: tudo roda em containers na sua máquina. O MinIO faz o papel
do S3, e o aluno **não precisa de conta nem de cartão**.

---

## 🎯 O que você vai aprender

| Conceito | A pergunta que ele responde |
|---|---|
| **Storage × compute** | "O dado sobrevive se eu desligar o processamento?" |
| **Formas de execução** | "Gerenciado, serverless ou cluster: o que paga menos ocioso?" |
| **Portabilidade** | "Esse serviço tem equivalente na AWS, Azure e Google Cloud?" |
| **FinOps** | "Quanto custa por mês, por volume e por região?" |
| **Menor privilégio** | "Quem só lê consegue apagar?" |
| **ADR** | "Por que escolhemos esta arquitetura?" |

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`** — todos os comandos começam com ele
* [ ] ~2 GB de RAM livres e ~3 GB de disco (as ferramentas da Jornada, baixadas uma vez)

> **Você não precisa instalar Python, DuckDB, MinIO nem o cliente `mc`.** Tudo roda em containers.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** e depois continue do
passo [3. Confira o terreno](#3-confira-o-terreno). **Todos os comandos são digitados no
terminal do Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

| Sistema | Como instalar o `make` |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## 📦 Instalar

Você vai precisar do Docker aberto. Só isso.

1. `make instalar` — baixa as ferramentas prontas da Jornada (só na primeira
   vez; depois fica guardado no seu computador).
2. `make subir` — liga tudo e deixa o ambiente pronto com os dados da Liga.

Pronto. Comece pela primeira pasta da trilha.

Dica: se um dia aparecer "há versão nova", é porque a Jornada melhorou as
ferramentas. Enquanto você estiver no meio de um desafio, nada muda. Quando
quiser atualizar, feche os desafios abertos e rode `make atualizar`.

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_cloud.git
cd jornada_dados_cloud
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_cloud ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_cloud` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira se você tem o `make`

<!-- rodar: shell -->
```bash
make --version
```

### 3. Confira o terreno

<!-- rodar: shell -->
```bash
make verificar
```

Todas as linhas com ✅. Porta ocupada? O próprio comando diz qual linha do `.env` trocar.

### 4. Instale as ferramentas e suba o ambiente

<!-- rodar: shell -->
```bash
make instalar
make subir
```

Na primeira vez, o `make instalar` baixa as ferramentas prontas da Jornada (as imagens da
família, alguns minutos) e o `make subir` liga tudo e gera os dados da Liga (deterministicos).
No fim, o console do MinIO fica em http://localhost:9122 (usuário `cloud-admin`, senha `cloud-admin-senha`).

### 5. Veja onde você está

<!-- rodar: shell -->
```bash
make status
```

```text
  servicos  2 de 2 prontos
   ● minio   ● lab

  0 ambiente          ✅ conferida
  1 storage/compute   ⬜ o data lake está vazio: suba os dados com make lake-carregar
  2 formas            ⬜ falta a tabela de tempo em trabalho/02_tempo.csv
  ...
  ➡️  Continue na etapa 1 - Storage e compute separados
```

### 6. Confira o ambiente (etapa 0)

<!-- rodar: shell -->
```bash
make conferir e=0
```

---

## 🗺️ A trilha

Leia o **roteiro** de cada etapa e siga os `make`. Toda etapa termina com `make conferir e=N`.

| # | Etapa (roteiro) | Você constrói | A prova |
|---|---|---|---|
| 1 | [Storage e compute separados](./trilha/01_storage-compute/README.md) | o lake no object storage e uma consulta | o compute é destruído e o dado continua |
| 2 | [Gerenciado, serverless ou cluster](./trilha/02_formas-execucao/README.md) | a tabela de tempo ocioso × uso | a tabela é coerente |
| 3 | [De um provedor a outro](./trilha/03_provedores/README.md) | a equivalência AWS/Azure/GCP | cada componente tem correspondente nos três |
| 4 | [A conta](./trilha/04_a-conta/README.md) | a estimativa de três cenários | fecha com a planilha do repositório |
| 5 | [Segurança básica](./trilha/05_seguranca/README.md) | a política e a chave de leitura | a chave de leitura não escreve |
| 6 | [A decisão](./trilha/06_a-decisao/README.md) | o ADR da arquitetura | atende escala, custo e localização |
| — | [Desafios](./desafios/desafios.md) | o que você quiser | os seus entregáveis |

Tempo estimado: de 3 a 4 horas. O ambiente guarda o seu progresso entre uma aula e outra.

O que você produz fica na pasta **`trabalho/`** (fora do git).

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

---

## 🧭 Onde eu parei? Fiz certo?

```bash
make status          # onde eu parei? os serviços e o resumo de cada etapa
make conferir e=4    # fiz certo? a etapa 4, item por item
make conferir        # todas
make progresso       # o seu placar
```

As conferências olham o **estado** (os objetos no storage e os arquivos em `trabalho/`),
nunca o que você digitou, e não mexem no seu trabalho.

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da Liga abre um chamado, e o problema
aparece **no seu ambiente**. São 9 no total: 3 do 🟢 Júnior (`j1` a `j3`), 3 do 🟡 Pleno
(`p1` a `p3`) e 3 do 🔴 Sênior (`s1` a `s3`), do mais guiado ao mais aberto.

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado `j1`: cria o problema e mostra o pedido |
| `make dica c=j1` | a próxima dica (são 3: onde olhar, o que está errado, como resolver) |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos |

> Quem é da Liga Sudoers (Os escolhidos) abre os chamados pela **Jornada**, na tela
> **Meu trabalho**, onde cada chamado tem relógio e vale 🪙 tokens de conhecimento.

Para quem mantém o repositório: [como os chamados são feitos](./cenarios/README.md).

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **MinIO (object storage)** | API em `localhost:9121`, console em http://localhost:9122 | o seu data lake (faz o papel do S3) |
| **lab** | — (você usa pelo `make`) | a bancada: Python, DuckDB, pyarrow e o `mc` |

Usuário e senha do MinIO: `cloud-admin` / `cloud-admin-senha` (só na sua máquina).

---

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre nuvem e infraestrutura.

**Cloud em 1 minuto**

- [Cloud  A Revolução Tecnológica para Negócios](https://www.youtube.com/shorts/-9fWGyLAz_I)
- [Data Centers e Computação Distribuída  Nova Era](https://www.youtube.com/shorts/eoNOCNRgxjU)
<!-- videos:fim apoio -->

## 📺 Playlist

Para assistir em vídeo, a playlist [A História do Bit](https://www.youtube.com/playlist?list=PLN6BLxkzCZuM) (opcional).

Deixe seu like e comentário nos vídeos do YouTube, isso ajuda e incentiva nosso trabalho.

---

## 📚 Material de apoio

* [💲 Planilha de preços](./precos/README.md) — a fonte da conta da etapa 4
* [📄 Modelo de ADR](./templates/adr.md) — reaproveitado do `system_design_banco`
* [📖 Glossário](./docs/glossario.md)
* [🪟 Preparando o Windows](./docs/windows.md)
* [✅ Checklist do aluno](./docs/checklist.md)
* [❓ FAQ](./docs/faq.md)
* [⌨️ Comandos](./docs/comandos.md)
* [👩‍💻 Perfis](./docs/perfis.md)
* [🔗 Integração com os outros repositórios](./integracao/README.md) — **opcional**

---

## 🤝 Contribuição

Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request*. Antes:
`make testar-trilha`, `make testar-cenarios` e `make testar-docs`.

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_storage-compute/README.md](./trilha/01_storage-compute/README.md)

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas e artigos mais longos, para quem quer ir além da trilha.

**Processamento massivo paralelo**

- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo

**A nuvem e a evolução humana**

- [A Revolução da Cloud e a Evolução Humana: Um Paralelo Inesperado](https://medium.com/@aquino.vale/a-revolu%C3%A7%C3%A3o-da-cloud-e-a-evolu%C3%A7%C3%A3o-humana-um-paralelo-inesperado-1bb4329a1f5e) — artigo

**Para onde a infraestrutura caminha**

- [Capítulo 09 — A Era dos Agentes: Quando a Inteligência Aprendeu a Agir](https://medium.com/@aquino.vale/cap%C3%ADtulo-09-a-era-dos-agentes-quando-a-intelig%C3%AAncia-aprendeu-a-agir-57b36771e457) — artigo
<!-- videos:fim aprofundar -->
