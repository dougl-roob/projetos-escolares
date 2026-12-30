from flask import Flask, render_template, request, redirect, url_for, session, flash
from model.jogo import Jogo
from controller.jogoController import JogoController, jogo_bp
import mysql.connector
from mysql.connector import Error
import os

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'

app.register_blueprint(jogo_bp)

controller = JogoController()

comentario_controller = None

def get_comentario_controller():
    global comentario_controller
    if comentario_controller is None:
        from controller.comentarioController import ComentarioController
        comentario_controller = ComentarioController()
    return comentario_controller

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='gamehub',
            user='root',
            password=os.environ.get('DB_PASSWORD', ''),
            port=3306
        )
        return connection
    except Error as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
        return None

@app.route('/')
def root():
    if 'usuario_logado' in session:
        return redirect(url_for('index'))
    else:
        return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')
        confirmar_senha = request.form.get('confirmar_senha')
        perfil = request.form.get('perfil')

        if not nome or not email or not senha or not confirmar_senha or not perfil:
            flash('Por favor, preencha todos os campos', 'danger')
            return render_template('register.html')

        if senha != confirmar_senha:
            flash('As senhas não coincidem', 'danger')
            return render_template('register.html')

        connection = get_db_connection()
        if connection is None:
            flash('Erro ao conectar ao banco de dados', 'danger')
            return render_template('register.html')

        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        existing_user = cursor.fetchone()
        if existing_user:
            flash('Usuário já cadastrado', 'danger')
            cursor.close()
            connection.close()
            return render_template('register.html')

        try:
            cursor.execute("INSERT INTO usuarios (email, senha, nome, perfil) VALUES (%s, %s, %s, %s)", (email, senha, nome, perfil))
            connection.commit()
        except Exception as e:
            flash(f'Erro ao salvar no banco de dados: {e}', 'danger')
            cursor.close()
            connection.close()
            return render_template('register.html')
        cursor.close()
        connection.close()

        flash('Cadastro realizado com sucesso! Faça login.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')

        connection = get_db_connection()
        if connection is None:
            flash('Erro ao conectar ao banco de dados', 'danger')
            return render_template('login.html')

        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE email = %s AND senha = %s", (email, senha))
        user = cursor.fetchone()
        cursor.close()
        connection.close()

        if (email == 'admin@admin.com' and senha == 'admin123') or user:
            nome = user['nome'] if user else 'Admin'
            perfil = user['perfil'] if user else 'admin'
            session['usuario_logado'] = {'email': email, 'nome': nome, 'perfil': perfil}
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Email ou senha incorretos', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('usuario_logado', None)
    flash('Logout realizado com sucesso!', 'success')
    return redirect(url_for('login'))

from functools import wraps

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario_logado' not in session:
            flash('Você precisa estar logado para acessar esta página', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def perfil_required(perfis):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'usuario_logado' not in session or session['usuario_logado']['perfil'] not in perfis:
                flash('Você não tem permissão para acessar esta página', 'danger')
                return redirect(url_for('erro_403'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    connection = get_db_connection()
    if connection is None:
        flash('Erro ao conectar ao banco de dados', 'danger')
        return redirect(url_for('index'))

    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')
        confirmar_senha = request.form.get('confirmar_senha')

        if not nome or not email:
            flash('Nome e email são obrigatórios', 'danger')
            return redirect(url_for('profile'))

        if senha and senha != confirmar_senha:
            flash('As senhas não coincidem', 'danger')
            return redirect(url_for('profile'))

        cursor = connection.cursor()
        try:
            if senha:
                cursor.execute("UPDATE usuarios SET nome = %s, email = %s, senha = %s WHERE email = %s",
                               (nome, email, senha, session['usuario_logado']['email']))
            else:
                cursor.execute("UPDATE usuarios SET nome = %s, email = %s WHERE email = %s",
                               (nome, email, session['usuario_logado']['email']))
            connection.commit()
            session['usuario_logado']['nome'] = nome
            session['usuario_logado']['email'] = email
            flash('Perfil atualizado com sucesso!', 'success')
        except Exception as e:
            flash(f'Erro ao atualizar perfil: {e}', 'danger')
        finally:
            cursor.close()
            connection.close()
        return redirect(url_for('profile'))

    # GET method
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT nome, email FROM usuarios WHERE email = %s", (session['usuario_logado']['email'],))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return render_template('profile.html', user=user)


@app.route('/index')
@login_required
def index():
    destaques = controller.listar_destaques()
    return render_template('index.html', jogos=destaques)

@app.route('/sobre')
@login_required
def sobre():
    return render_template('sobre.html')

@app.route('/categoria/<string:categoria>')
@login_required
def categoria(categoria):
    jogos_categoria = controller.buscar_jogos_por_filtros(categoria)
    return render_template('list_jogo.html', jogos=jogos_categoria, categoria=categoria)

@app.route('/addJogo')
@login_required
@perfil_required(['usuario', 'admin'])
def add_jogo():
    return render_template('add_jogo.html')

UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/pAddJogo', methods=['POST'])
@login_required
@perfil_required(['usuario', 'admin'])
def processar_add_jogo():
    titulo = request.form.get('titulo')
    desenvolvedor = request.form.get('desenvolvedor')
    ano = request.form.get('ano')
    genero = request.form.get('genero')
    sinopse = request.form.get('sinopse')
    idioma = request.form.get('idioma')
    plataforma = request.form.get('plataforma')
    classificacao = request.form.get('classificacao')
    avaliacao = request.form.get('avaliacao')

    imagem = None
    if 'imagem' in request.files:
        file = request.files['imagem']
        if file and allowed_file(file.filename):
            filename = file.filename
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            imagem = filename

    controller.adicionar_jogo(titulo, desenvolvedor, ano, genero, sinopse,
                            idioma, plataforma, classificacao, avaliacao, imagem)

    flash('Jogo adicionado com sucesso!', 'success')
    return redirect(url_for('list_jogos'))

@app.route('/listJogos')
@login_required
def list_jogos():
    lista = controller.listar_jogos()
    return render_template('list_jogo.html', jogos=lista)

@app.route('/search')
@login_required
def search():
    query = request.args.get('q', '')
    resultados = []
    if query:
        resultados = controller.buscar_jogos_por_filtros(query)
    return render_template('list_jogo.html', jogos=resultados, search_query=query)

@app.route('/jogo/<int:id>')
@login_required
def detalhes_jogo(id):
    jogo = controller.buscar_jogo(id)
    if jogo:
        comentarios = get_comentario_controller().listar_comentarios(id)
        media_avaliacao = get_comentario_controller().media_avaliacao(id)
        return render_template('detalhes_jogo.html', jogo=jogo, comentarios=comentarios, media_avaliacao=media_avaliacao)
    flash('Jogo não encontrado', 'danger')
    return redirect(url_for('index'))

@app.route('/editJogo/<int:id>')
@login_required
@perfil_required(['usuario', 'admin'])
def edit_jogo(id):
    jogo = controller.buscar_jogo(id)
    if jogo:
        return render_template('edit_jogo.html', jogo=jogo)
    flash('Jogo não encontrado', 'danger')
    return redirect(url_for('list_jogos'))

@app.route('/pEditJogo/<int:id>', methods=['POST'])
@login_required
@perfil_required(['usuario', 'admin'])
def processar_edit_jogo(id):
    titulo = request.form.get('titulo')
    desenvolvedor = request.form.get('desenvolvedor')
    ano = request.form.get('ano')
    genero = request.form.get('genero')
    sinopse = request.form.get('sinopse')
    idioma = request.form.get('idioma')
    plataforma = request.form.get('plataforma')
    classificacao = request.form.get('classificacao')
    avaliacao = request.form.get('avaliacao')
    destaque = request.form.get('destaque') == '1'

    imagem = None
    if 'imagem' in request.files:
        file = request.files['imagem']
        if file and allowed_file(file.filename):
            filename = file.filename
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            imagem = filename

    if controller.editar_jogo(id, titulo, desenvolvedor, ano, genero, sinopse, idioma, plataforma, classificacao, avaliacao, imagem, destaque):
        flash('Jogo atualizado com sucesso!', 'success')
        return redirect(url_for('list_jogos'))
    flash('Erro ao atualizar jogo', 'danger')
    return redirect(url_for('list_jogos'))

@app.route('/deleteJogo/<int:id>', methods=['POST'])
@login_required
@perfil_required(['usuario', 'admin'])
def delete_jogo(id):
    if controller.remover_jogo(id):
        flash('Jogo removido com sucesso!', 'success')
    else:
        flash('Erro ao remover jogo', 'danger')
    return redirect(url_for('list_jogos'))

@app.route('/marcarDestaque/<int:id>', methods=['POST'])
@login_required
@perfil_required(['usuario', 'admin'])
def marcar_destaque(id):
    if controller.marcar_destaque(id):
        flash('Jogo marcado como destaque!', 'success')
    else:
        flash('Erro ao marcar destaque', 'danger')
    return redirect(url_for('list_jogos'))

@app.route('/removerDestaque/<int:id>', methods=['POST'])
@login_required
@perfil_required(['usuario', 'admin'])
def remover_destaque(id):
    if controller.remover_destaque(id):
        flash('Destaque removido do jogo!', 'success')
    else:
        flash('Erro ao remover destaque', 'danger')
    return redirect(url_for('list_jogos'))

@app.route('/erro_403')
def erro_403():
    return render_template('erro_403.html'), 403


if __name__ == '__main__':
    app.run(debug=True)

@app.route('/adicionarComentario/<int:id_jogo>', methods=['POST'])
@login_required
@perfil_required(['avaliador', 'admin'])
def adicionar_comentario(id_jogo):
    texto = request.form.get('texto')
    avaliacao = request.form.get('avaliacao')
    usuario = session.get('usuario_logado')
    if not texto or not avaliacao:
        flash('Comentário e avaliação são obrigatórios.', 'danger')
        return redirect(url_for('detalhes_jogo', id=id_jogo))
    get_comentario_controller().adicionar_comentario(id_jogo, usuario['email'], texto, avaliacao)
    flash('Comentário adicionado com sucesso!', 'success')
    return redirect(url_for('detalhes_jogo', id=id_jogo))
