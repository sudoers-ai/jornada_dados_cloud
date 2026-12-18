# ==========================================================================
# Liga Sudoers - Fundamentos de cloud e decisoes de arquitetura - atalhos
#
#   make ajuda      lista tudo
#
# Todo make corresponde a comandos docker (veja docs/comandos.md).
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item; N de 0 a 6)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC     := docker compose
NO_LAB := $(DC) exec -T lab

# o lab roda com o seu usuario (os arquivos salvos em trabalho/ ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_MINIO PORTA_MINIO_CONSOLE

# --- familia de imagens e momento dos dados (peca comum: nao editar liga.mk) ---
# Este curso le arquivos (nao tem banco): o "banco" do liga.mk e o servico de
# uso unico liga-dados, que entrega o momento no volume 'momento'; o momento
# instalado vem do arquivo dados/MOMENTO.json.
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
LIGA_CMD_MOMENTO    = sed -n 's/.*"momento"[^"]*"\([^"]*\)".*/\1/p' dados/MOMENTO.json 2>/dev/null
include liga.mk

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        lake-carregar ler-duckdb ler-pyarrow compute-fora forma-gerenciado forma-serverless \
        forma-cluster chave conferir progresso gabarito mc \
        cenario dica cenarios testar-trilha testar-cenarios testar-docs \
        testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Fundamentos de cloud e decisoes de arquitetura"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-18s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 storage/compute, 2 formas,"
	@echo "  3 provedores, 4 a conta, 5 seguranca, 6 a decisao"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso ## sobe o MinIO e o lab, e carrega os dados da Liga na primeira vez
	$(DC) up -d minio liga-dados lab
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_LAB) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Console do MinIO: http://localhost:$${PORTA_MINIO_CONSOLE:-9122}  (usuario cloud-admin / senha cloud-admin-senha)"
	@echo "  Primeira vez? Continue em trilha/01_storage-compute/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## (re)gera os dados da Liga e garante o bucket do lake
	@bash scripts/esperar.sh
	@$(NO_LAB) bash carga/carregar.sh

status:      ## onde eu parei? os servicos e o que ja foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o object storage (o seu trabalho em trabalho/ continua na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=minio)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

mc:          ## roda o cliente mc (make mc args="ls local/liga-lake")
	@$(NO_LAB) sh -c 'mc alias set local "$$S3_ENDPOINT" "$$AWS_ACCESS_KEY_ID" "$$AWS_SECRET_ACCESS_KEY" >/dev/null; mc $(args)'

# --------------------------------------------------------------- trabalho
lake-carregar:    ## sobe os dados da Liga para o object storage (etapa 1)
	@bash scripts/esperar.sh
	@$(NO_LAB) python -m liga.lake carregar

ler-duckdb:       ## le o lake com o motor DuckDB (etapa 1)
	@$(NO_LAB) python -m liga.lake ler duckdb

ler-pyarrow:      ## le o MESMO objeto com o motor pyarrow (etapa 1)
	@$(NO_LAB) python -m liga.lake ler pyarrow

compute-fora:     ## destroi e recria o compute (o lab); o dado no storage continua (etapa 1)
	$(DC) rm -sf lab
	$(DC) up -d lab
	@bash scripts/esperar.sh
	@echo "  compute recriado. O dado continua no object storage: make ler-duckdb"

forma-gerenciado: ## roda o job no servico sempre ligado (etapa 2)
	@$(NO_LAB) python -m liga.formas gerenciado

forma-serverless: ## sobe um container so para o job e o descarta (etapa 2)
	$(DC) run --rm lab python -m liga.formas serverless

forma-cluster:    ## sobe varias copias efemeras para o job (etapa 2)
	$(DC) run --rm lab python -m liga.formas cluster
	$(DC) run --rm lab python -m liga.formas cluster

chave:            ## cria a chave de leitura a partir da sua politica (make chave f=trabalho/05_politica.json)
	@test -n "$(f)" || (echo "uso: make chave f=trabalho/05_politica.json" && exit 1)
	@$(NO_LAB) python -m liga.seguranca criar $(f)

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@if [ -n "$(e)" ]; then \
	   bash scripts/conferir.sh "$(e)"; \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   bash scripts/esperar.sh && $(NO_LAB) python -m liga.conferir; \
	 fi

progresso:   ## o seu placar: o que ja esta pronto na trilha
	@bash scripts/esperar.sh
	@$(NO_LAB) python -m liga.progresso

gabarito:    ## aplica a RESPOSTA pronta de uma etapa (make gabarito e=3; sem e=, todas)
	@bash scripts/esperar.sh
	@$(NO_LAB) python -m liga.gabarito $(e)

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-trilha: ## (manutencao) aplica o gabarito do zero e confere todas as etapas
	@bash scripts/esperar.sh
	@$(NO_LAB) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_LAB) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

testar-docs: ## (manutencao) sentinela da familia + links, alvos make e arquivos citados (sem Docker)
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos
	@python3 tests/conferir_docs.py

# -------------------------------------------------------- provas (publico/privado)
testar-sem-solucao: subir ## (prova publica) etapas e chamados reprovam sem nada feito + docs
	@bash scripts/esperar.sh
	@$(NO_LAB) python tests/testar_sem_solucao.py
	@$(MAKE) --no-print-directory testar-cenarios
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES=<pasta>: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta das solucoes>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory testar-trilha
	@$(MAKE) --no-print-directory testar-cenarios s=$(SOLUCOES)
	@$(MAKE) --no-print-directory testar-docs
