# 🪟 Preparando o Windows (WSL2 + Docker Desktop + make)

> ⬅️ [README principal](../README.md)

A maioria da turma está no Windows. Faça este guia uma vez (uns 20 minutos). Depois,
**todos os comandos da trilha são digitados no terminal do Ubuntu (WSL)**, nunca no PowerShell.

## 1. Instale o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando ele pedir. Vai abrir um Ubuntu e pedir um usuário e uma senha.

## 2. Instale o Docker Desktop

Baixe em https://www.docker.com/products/docker-desktop/ e instale. Em
**Settings → Resources → WSL Integration**, ligue a integração com o seu Ubuntu.

## 3. No Ubuntu, instale as ferramentas e baixe o repositório

Digite uma linha de cada vez:

```bash
sudo apt update && sudo apt install -y make git
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_cloud.git
cd jornada_dados_cloud
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

> ⚠️ Guarde o repositório **dentro** do Ubuntu (em `~/jornada`), não em `/mnt/c/...`: no disco do
> Windows tudo fica lento e às vezes quebra permissão.

## 4. Confira e suba

```bash
make verificar
make subir
```

O console do MinIO abre no navegador do **próprio Windows**: http://localhost:9122.

Pronto. Volte ao [README](../README.md#️-começando-em-5-minutos), passo 3.
