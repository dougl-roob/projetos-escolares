# [Projeto do 3 ano] 🎮

Sistema de gerenciamento de jogos eletrônicos desenvolvido em Python com Flask.

## 🚀 Como Rodar

1. Instale as dependências:
   ```bash
   pip install flask mysql-connector-python
   ```

2. Crie o banco MySQL (opcional - para usuários e comentários):
   ```bash
   mysql -u root -p < dao.sql
   ```

3. Inicie o aplicativo:
   ```bash
   python app.py
   ```

4. Acesse: http://127.0.0.1:5000

## 🔐 Login Padrão

- **Email:** admin@admin.com
- **Senha:** admin123

## 📁 Estrutura do Projeto

```
scat delicioso/
├── app.py                          # Aplicação Flask principal
├── dao.sql                         # Schema do banco MySQL
├── model/
│   └── jogo.py                     # Modelo de dados Jogo
├── controller/
│   ├── jogoController.py           # Controlador de jogos
│   └── comentarioController.py     # Controlador de comentários
├── dao/
│   ├── jogoDAO.py                  # Data Access Object (SQLite)
│   └── comentarioDAO.py            # Data Access Object (MySQL)
├── static/
│   ├── css/                        # Estilos (auth.css, base.css)
│   ├── js/                         # Scripts (animations.js)
│   └── uploads/                    # Imagens enviadas pelos usuários
└── templates/                      # Templates HTML (17 páginas)
```

## 🛠️ Funcionalidades

- ✅ Cadastro e login de usuários
- ✅ CRUD completo de jogos (criar, ler, atualizar, deletar)
- ✅ Busca de jogos por título/gênero/etc.
- ✅ Marcar jogos como destaque
- ✅ Sistema de comentários e avaliações
- ✅ Upload de imagens para jogos
- ✅ Perfil de usuário
- ✅ API RESTful para jogos

## 📦 Tecnologias

- Python 3.12+
- Flask 3.1.3
- MySQL Connector Python
- SQLite (jogos)
- MySQL (usuários e comentários)
- Bootstrap 5.2.3
- HTML5, CSS3, JavaScript

## 👨‍💻 Autor

dougl-roob - [GitHub](https://github.com/dougl-roob)