# Sistema de Gerenciamento de Jogos (3º Ano)

## 📜 Descrição
Sistema web completo desenvolvido com Python/Flask para gerenciamento de um acervo de jogos eletrônicos, incluindo autenticação, CRUD (criação, leitura, atualização e exclusão) e sistema de comentários.

## 🛠️ Tecnologias
- **Back-end:** Python, Flask, MySQL Connector.
- **Banco de Dados:** MySQL (usuários e comentários) e SQLite (jogos).
- **Front-end:** Bootstrap 5, HTML5, CSS3, JavaScript.

## ✨ Funcionalidades
- ✅ Cadastro e login de usuários.
- ✅ CRUD completo de jogos.
- ✅ Sistema de comentários e avaliações.
- ✅ Upload de imagens de jogos.
- ✅ API RESTful para manipulação de jogos.

## 👨‍💻 Minha Contribuição
Desenvolvi este projeto individualmente, implementando toda a lógica do servidor, a integração com dois bancos de dados diferentes (MySQL e SQLite), o sistema de autenticação e as interfaces dinâmicas com Bootstrap.

## 🧠 O que aprendi
- Gerenciamento de bancos de dados relacionais e Data Access Objects (DAO).
- Autenticação e segurança básica em aplicações web.
- Integração de bibliotecas front-end como Bootstrap para um design responsivo.
- Manipulação de arquivos (uploads) no servidor.

## 🚀 Como rodar
1. Instale as dependências:
   ```bash
   pip install flask mysql-connector-python
   ```
2. Inicie o servidor:
   ```bash
   python app.py
   ```
3. Acesse `http://127.0.0.1:5000`.

*(Nota: Como o banco de dados depende de uma configuração local do MySQL, certifique-se de que o servidor esteja rodando ou que o `dao.sql` tenha sido importado).*

---

### 🎙️ Para a sua entrevista (Dica de 30s)
"Este projeto foi um marco no meu aprendizado, onde construí um sistema de gerenciamento de jogos completo. O foco foi a integração de back-end com banco de dados MySQL e SQLite, além de implementar autenticação de usuários e um CRUD completo. Foi onde aprendi a lidar com segurança, uploads de arquivos e como estruturar uma aplicação web profissional."

### ❓ Perguntas que podem te fazer:
1. **Por que você decidiu usar dois tipos de banco de dados (MySQL e SQLite)?**
2. **Como você trataria a segurança contra ataques de SQL Injection neste código?**
3. **Explique a diferença entre o seu Controller e o seu DAO (Data Access Object).**
