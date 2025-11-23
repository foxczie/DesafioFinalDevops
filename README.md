
# 🎯 **Projeto: Deploy Automatizado de Aplicação Flask com Docker + CI/CD**

Este projeto consiste em uma aplicação Flask conteinerizada com **Docker**, integrada a um pipeline de **CI/CD com GitHub Actions** e publicada automaticamente na nuvem através do **Render**.
O objetivo é garantir um fluxo totalmente automatizado: testes → validação → build da imagem → deploy.

Repositório do projeto:
👉 **[https://github.com/foxczie/DesafioFinalDevops.git](https://github.com/foxczie/DesafioFinalDevops.git)**

---

# 🛠️ **Tecnologias Utilizadas**

* **Flask** — Framework base da aplicação
* **Docker** — Ambiente de execução e empacotamento
* **GitHub Actions** — Pipeline automatizado de CI/CD
* **Render** — Plataforma utilizada para deploy automático

---

# 🧪 **Criação dos Testes**

Os testes unitários foram criados dentro do diretório:

```
tests/test_app.py
```

Esse arquivo verifica:

* Se a rota retorna corretamente a lista de itens
* Se a rota protegida aceita requisições com token válido
* Se requisições POST no endpoint de login permanecem bloqueadas

Esses testes garantem o comportamento esperado antes de qualquer deploy.

---

# 🐳 **Dockerfile**

Foi criado um **Dockerfile** responsável por empacotar a aplicação Flask.
Ele instrui o Docker a:

* Usar uma imagem base **Python 3.11**
* Copiar o projeto para dentro do container
* Instalar todas as dependências
* Executar a aplicação Flask

---

# 🏗️ **Construção do Container Docker**

Para gerar a imagem, foi utilizado:

```bash
docker build -t api-python .
```

Em seguida, o container foi executado com:

```bash
docker run -p 1313:1313 api-python
```

Após isso, a aplicação pôde ser acessada em:

👉 **[http://127.0.0.1:1313](http://127.0.0.1:1313)**

---

# 🐙 **Docker Compose**

Foi criado também um arquivo **docker-compose.yml** para facilitar a subida da aplicação, centralizando a execução e evitando a necessidade de repetir comandos longos do Docker manualmente.

---

# ⚙️ **CI/CD com GitHub Actions**

Um workflow automatizado foi criado em:

```
.github/workflows/ci.yml
```

Ele executa automaticamente:

* Testes unitários
* Validação do código
* Disparo do deploy no Render (caso tudo esteja correto)

Esse fluxo garante que somente versões estáveis sejam publicadas.

---

# ☁️ **Configuração do Render + GitHub Actions**

O Render foi configurado como destino final do deploy, seguindo este fluxo:

1. Criar um novo **Web Service**
2. Selecionar o repositório no GitHub
3. Render identifica automaticamente o **Dockerfile**
4. Definir a branch `main` como fonte
5. Gerar um **Deploy Hook**
6. Adicionar no GitHub Secrets:

   * Deploy Hook
   * Docker User
   * Docker Pass

Isso permite que o GitHub Actions envie o comando de deploy sempre que o pipeline obter sucesso.

---

# 🚀 **Deploy Automático**

Quando um novo código é enviado para a branch **main**, acontece o seguinte:

1. GitHub Actions executa os testes
2. Se tudo estiver correto → aciona o Deploy Hook
3. O Render constrói a imagem a partir do Dockerfile
4. Uma nova versão da aplicação é publicada de forma automática

Esse processo garante velocidade, segurança e padronização nas entregas.

