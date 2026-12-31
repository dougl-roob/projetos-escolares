# ConectaBox - Sistema de Doações (Projeto em Grupo - 3º Ano)

## 📜 Descrição
Sistema web desenvolvido em grupo durante o 3º ano do curso técnico. A plataforma conecta pessoas que desejam doar produtos com pessoas que precisam obtê-los. Os usuários podem cadastrar produtos com imagens, pesquisar itens disponíveis, solicitar produtos e acompanhar o status das doações. O administrador controla a aprovação de produtos, gerencia usuários e libera pedidos de obtenção.

## 🛠️ Tecnologias
- **Back-end:** Python, Flask, Flask-SQLAlchemy
- **Banco de Dados:** SQLite (arquivo `dados.db`)
- **Front-end:** HTML5, CSS3, JavaScript

## ✨ Funcionalidades
- Cadastro e login de usuários
- Cadastro de produtos com imagem (descrição, tamanho, categoria, cor, marca)
- Listagem de produtos disponíveis com barra de pesquisa
- Carrinho/interesses: adicionar produtos à lista de interesse
- Solicitação de produtos (cria pedido de obtenção)
- Perfil do usuário (editar e excluir conta)
- Área do administrador com login seguro:
  - Gerenciamento de usuários (bloquear, desbloquear, excluir)
  - Aprovação e rejeição de produtos
  - Liberação de pedidos de obtenção
  - Visualização de produtos obtidos

## 👨‍💻 Minha Contribuição (Módulo Admin)
Desenvolvi o módulo de administrador do sistema **em dupla com um colega**, cuidando das funcionalidades de gestão administrativa do site (aprovação de produtos, gerenciamento de usuários e liberação de pedidos).

## 🧠 O que aprendi
- Como trabalhar em equipe em um projeto real (divisão de responsabilidades).
- Aplicação de arquitetura MVC em um projeto de grupo.
- Desenvolvimento de funcionalidades de gestão (back-end).

## 🚀 Como rodar
1. Entre na pasta do projeto:
   ```bash
   cd projeto_em_grupo
   ```
2. Instale as dependências:
   ```bash
   pip install flask flask_sqlalchemy werkzeug
   ```
3. Inicie o servidor:
   ```bash
   python app.py
   ```
4. Acesse `http://127.0.0.1:5000`
