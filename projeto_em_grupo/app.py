from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.security import check_password_hash, generate_password_hash
import utils
from sqlalchemy import text
#-------------Para upload de imagem-----------------
import os
from werkzeug.utils import secure_filename
import uuid
#---------------------------------------------------
from datetime import datetime

# Importação do BDD
from modelos.classes import *
# Importação do DAO
from dao import usuario as u, produto as p, meusInteresses as mi, pedidos as pedidos_dao, produtosObtidos as obtidos_dao

app = utils.criar_app()

# Inicializar listas globais para mensagens, doações e usuários
messages = []
donations = []
users = []

# --- Garantir que a coluna 'status' exista no banco (adiciona se necessário) ---
def garantir_coluna_status(app):
    """Garante que a coluna 'status' exista na tabela produto"""
    with app.app_context():
        conn = db.engine.connect()
        try:
            # Usando text() para tornar a string executável
            res = conn.execute(text("PRAGMA table_info(produto);")).fetchall()
            colunas = [r[1] for r in res]
            if 'status' not in colunas:
                conn.execute(text("ALTER TABLE produto ADD COLUMN status VARCHAR(30) DEFAULT 'Disponível';"))
                print("Coluna 'status' adicionada na tabela produto.")
        finally:
            conn.close()

# --- Garantir que a coluna 'notificado' exista no banco (adiciona se necessário) ---
def garantir_coluna_notificado(app):
    """Garante que a coluna 'notificado' exista na tabela produto"""
    with app.app_context():
        conn = db.engine.connect()
        try:
            # Usando text() para tornar a string executável
            res = conn.execute(text("PRAGMA table_info(produto);")).fetchall()
            colunas = [r[1] for r in res]
            if 'notificado' not in colunas:
                conn.execute(text("ALTER TABLE produto ADD COLUMN notificado BOOLEAN DEFAULT 0;"))
                print("Coluna 'notificado' adicionada na tabela produto.")
        finally:
            conn.close()

# Chama ao iniciar a aplicação
garantir_coluna_status(app)
garantir_coluna_notificado(app)


# --- Página Inicial - RAYSSA & JENIFFER
@app.route('/')
def principal():
    email = session.get('usuarioLogado')
    usuario = u.buscarEmail(email) if email else None

    # Exibir apenas produtos com status 'Disponível'
    produtos = p.exibir_disponiveis()

    # Se o usuário estiver logado, remove os produtos dele da lista
    if usuario:
        produtos = [prod for prod in produtos if prod.id_doador != usuario.id]

    return render_template("Página_Inicial/pagina_inicial.html", produtos=produtos)
#---------------------------------------------------------------------------------------------------------------

# --- Barra de pesquisa - RAYSSA & JENIFFER
@app.route('/campo_pesquisa')
def campo_pesquisa():
    termo = request.args.get('pesquisa', '').strip()
    email = session.get('usuarioLogado')
    usuario = u.buscarEmail(email) if email else None

    # Só produtos disponíveis e aprovados
    produtos = p.exibir_disponiveis()

    # Aplica filtro de busca
    if termo:
        termo_lower = termo.lower()
        produtos = [
            produto for produto in produtos
            if (
                termo_lower in produto.nome.lower() or
                termo_lower in (produto.categorias or "").lower()
            )
        ]


    # Remove produtos do próprio usuário logado
    if usuario:
        produtos = [prod for prod in produtos if prod.id_doador != usuario.id]

    return render_template("Página_Inicial/pagina_inicial.html", produtos=produtos, termo=termo)
#---------------------------------------------------------------------------------------------------------------

# ---------------------------------- USUÁRIO ---------------------------------------------------------------------
# -- Cadastro e Login - ISABELLI
# Cadastro
@app.route('/cadastro_usuario')
def cadastro_usuario():
    return render_template('Usuario/paginacadrasto.html')

@app.route('/processamento_cadastro', methods=['POST'])
def processamento_cadastro():

    if request.method == "POST":

        nome = request.form.get('nome_usuario')
        email = request.form.get('email_usuario')
        senha = request.form.get('senha_usuario')
        confirma_senha = request.form.get('confirma_senha')
        
        #Verifica o nome, o email e a senha
        usuarios = u.exibirTudo()

        for usuario in usuarios:
            if nome == usuario.nome:
                flash("Esse nome já existe, tente novamente.","danger")
                return redirect(url_for('cadastro_usuario'))

            if email == usuario.email:
                flash("Esse E-mail já está cadastrado, tente novamente.","danger")
                return redirect(url_for('cadastro_usuario'))

        if senha != confirma_senha:
            flash("Senha e Confima Senha estão diferentes. Tente novamente.","danger")
            return redirect(url_for('cadastro_usuario'))

        # Cadastro válido
        usuario=Usuario(nome=nome, email=email, senha=senha, confSenha=confirma_senha)

        u.adicionar(usuario)

    flash(nome +" - Cadastro feito com sucesso","success")   

    return redirect(url_for('login_usuario'))

# Login
@app.route('/login_usuario')
def login_usuario():
    return render_template('Usuario/paginalogin.html')

@app.route('/processamento_login', methods=['POST'])
def processamento_login():

    email = request.form.get('email_do_usuario')
    senha = request.form.get('senha_do_usuario')

    usuarios = u.exibirTudo()

    achou = False
    usuario_encontrado = None
    for i in usuarios:
        if(email == i.email and senha == i.senha):
            achou=True
            usuario_encontrado = i
            break

    if(achou == True):
        if usuario_encontrado.bloqueado:
            flash("Sua conta foi bloqueada pelo administrador.", "danger")
            return redirect(url_for('login_usuario'))
        session['usuarioLogado'] = email
        flash(email +" - Login feito com sucesso!", "success")
        return redirect(url_for('principal'))
    else:
        flash(email +" - Login Incorreto, verifique seus dados e tente novamente.", "danger")
        return redirect(url_for('login_usuario'))
#---------------------------------------------------------------------------------------------------------------

# -- Perfil - Giovanna
@app.route('/perfil_usuario')
def perfil_usuario():
    email = session.get('usuarioLogado')
    if not email:
        flash("Você precisa estar logado para acessar o perfil.", "danger")
        return redirect(url_for('login_usuario'))
    usuario = u.buscarEmail(email)
    if not usuario:
        flash("Usuário não encontrado.", "danger")
        return redirect(url_for('login_usuario'))
    return render_template("Usuario/perfil_usuario.html", usuario=usuario)

# Processamento para editar perfil
@app.route('/processamento_perfil_editar', methods=['POST'])
def processamento_perfil_editar():
    email = session.get('usuarioLogado')
    if not email:
        flash("Você precisa estar logado para editar o perfil.", "danger")
        return redirect(url_for('login_usuario'))
    
    usuario = u.buscarEmail(email)
    if not usuario:
        flash("Usuário não encontrado.", "danger")
        return redirect(url_for('login_usuario'))

    novo_nome = request.form.get('nome_usuario')
    novo_email = request.form.get('email_usuario')
    nova_senha = request.form.get('senha_usuario')
    confirmar_senha = request.form.get('confirmar_senha')

    if nova_senha != confirmar_senha:
        flash("Senha e confirmação de senha são diferentes.", "danger")
        return redirect(url_for('perfil_usuario'))

    if novo_email != usuario.email:
        # Verifique se o novo email já existe em outro usuário
        outro_usuario = u.buscarEmail(novo_email)
        if outro_usuario:
            flash("Este e-mail já está em uso.", "danger")
            return redirect(url_for('perfil_usuario'))

    if novo_nome:
        usuario.nome = novo_nome
    if novo_email:
        usuario.email = novo_email
    if nova_senha:
        usuario.senha = nova_senha
    if confirmar_senha:
        usuario.confSenha = confirmar_senha

    u.editar(usuario)
    session['usuarioLogado'] = usuario.email
    flash("Perfil atualizado com sucesso.", "success")
    return redirect(url_for('perfil_usuario'))

# Processamento para excluir perfil
@app.route('/processamento_perfil_excluir', methods=['POST'])
def processamento_perfil_excluir():
    email = session.get('usuarioLogado')
    if not email:
        flash("Você precisa estar logado para excluir a conta.", "danger")
        return redirect(url_for('login_usuario'))
    
    usuario = u.buscarEmail(email)
    if not usuario:
        flash("Usuário não encontrado.", "danger")
        return redirect(url_for('login_usuario'))
    
    # Excluir usuário do banco
    u.excluir(usuario) 
    
    # Limpar sessão para logout
    session.pop('usuarioLogado', None)
    
    flash("Conta excluída com sucesso.", "success")
    return redirect(url_for('principal'))

# Logout do usuário
@app.route('/sair')
def sair():
    session.pop('usuarioLogado', None)
    flash("Você saiu da sua conta.", "success")
    return redirect(url_for('principal'))

#---------------------------------------------------------------------------------------------------------------

# ---------------------------------- PRODUTO ---------------------------------------------------------------------
# Produto - RAQUEL
# Cadastrar
@app.route('/cadastrar_produto')
def cadastrar_produto():
	return (render_template("Produto/cadastrar_produto.html"))

@app.route('/processamento_cadastrar_produto', methods=['POST']) 
def processamento_cadastrar_produto():
    nome=request.form.get('nome')
    descricao=request.form.get('descricao')
    tamanho=request.form.get('tamanho')
    categoria=request.form.get('categoria')
    cor=request.form.get('cor')
    marca=request.form.get('marca')
    
    imagem = request.files.get('imagem')
    imagem_nome_final = None

    if imagem and imagem.filename != "": #Verifica se a imagem foi enviada
        # Gera um nome único com UUID
        ext = os.path.splitext(imagem.filename)[1]
        nome_foto = str(uuid.uuid4())
        filename = secure_filename(f"{nome_foto}{ext}")
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

        imagem.save(filepath)
        imagem_nome_final = filename

    email = session.get('usuarioLogado')
    usuario = u.buscarEmail(email)

    produto=Produto(nome=nome, descricao=descricao, tamanho=tamanho, categorias=categoria, cor=cor, marca=marca, imagem=imagem_nome_final, id_doador=usuario.id)
    p.adicionar(produto)

    flash("Produto cadastrado com sucesso! Ele aparecerá no site após aprovação do administrador.", "success")

    return redirect(url_for("produtos_cadastrados"))

# Produtos Cadastrados
@app.route('/produtos_cadastrados')
def produtos_cadastrados():
    email = session.get('usuarioLogado')
    usuario = u.buscarEmail(email)
    # Verificar notificações de aprovação
    produtos_usuario = [p for p in p.exibirTudo() if p.id_doador == usuario.id]
    for produto in produtos_usuario:
        if produto.aprovado and not produto.notificado:
            flash(f"Seu produto '{produto.nome}' foi aprovado e está disponível no site.", "success")
            produto.notificado = True
            p.editar()
    return render_template("Produto/produto_cadastrado.html", usuario=usuario)

# Editar
@app.route('/editar_produto/<int:id>')
def editar_produto(id):
    produto = p.buscarID(id)
    return render_template("Produto/editar_produto.html", produto=produto)

@app.route('/processamento_editar_produto/<int:id>', methods=['POST'])
def processamento_editar_produto(id):
    produto = p.buscarID(id)

    nome=request.form.get('nome')
    descricao=request.form.get('descricao')
    tamanho=request.form.get('tamanho')
    categoria=request.form.get('categoria')
    cor=request.form.get('cor')
    marca=request.form.get('marca')
    imagem = request.files.get("imagem")

    imagem_nome_final = produto.imagem 

    if imagem and imagem.filename != "":
        if produto.imagem:
            imagem_antiga_path = os.path.join(app.config["UPLOAD_FOLDER"], produto.imagem)
            if os.path.exists(imagem_antiga_path):
                os.remove(imagem_antiga_path)
        #------Gera um nome único com UUID------------
        ext = os.path.splitext(imagem.filename)[1]
        nome_imagem = str(uuid.uuid4())
        filename = secure_filename(f"{nome_imagem}{ext}")
        #---------------------------------------------
        imagem.save( os.path.join(app.config["UPLOAD_FOLDER"], filename) )
        imagem_nome_final = filename
        
    produto.nome=nome
    produto.descricao=descricao
    produto.tamanho=tamanho
    produto.categorias=categoria
    produto.cor=cor
    produto.marca=marca
    produto.imagem=imagem_nome_final

    p.editar()

    return redirect(url_for("produtos_cadastrados"))

# Excluir
@app.route('/processamento_excluir_produto/<int:id>')
def processamento_excluir_produto(id):
    produto = p.buscarID(id)
    if produto.imagem:
        imagem_path = os.path.join(app.config["UPLOAD_FOLDER"], produto.imagem)
        if os.path.exists(imagem_path):
            os.remove(imagem_path)
    p.excluir(produto)
    return redirect(url_for("produtos_cadastrados", produto = produto))

# Sacolinha/Carrinho do usuário - RAYSSA & JENIFFER
@app.route('/meusInteresses')
def meusInteresses():
    email = session.get('usuarioLogado')
    usuario = u.buscarEmail(email)

    produtosCadastrados = p.exibirTudo()
    interesses = mi.exibirPorUsuario(usuario)

    return render_template("Produto/meus_interesses.html", interesses=interesses, produtosCadastrados=produtosCadastrados)

@app.route('/adicionar_meusInteresses/<int:id>')
def adicionar_meusInteresses(id):
    produto = p.buscarID(id)
    email = session.get('usuarioLogado')
    usuario = u.buscarEmail(email)
    
    if produto and usuario:
        interesse_existente = mi.buscarUP(usuario, produto)

        if interesse_existente:
            flash('O produto já foi adicionado ao seu carrinho.', 'danger')
        else:
            novo_interesse = MeusInteresses(id_usuario=usuario.id, id_produto=produto.id)
            mi.adicionar(novo_interesse)
            flash('Produto adicionado ao carrinho.', 'success')
    else:
        flash('Não foi possível adicionar o produto.', 'danger')

    return redirect(url_for("meusInteresses"))

@app.route('/excluir_meuInteresse<int:id>')
def excluir_meuInteresse(id):
    interesse = mi.buscarID(id)

    if interesse:
        mi.excluir(interesse)
        flash('Produto removido do carrinho.', 'success')
    else:
        flash('Interesse não encontrado.', 'danger')

    return redirect(url_for("meusInteresses"))


# Obter Produto - RAYSSA & JENIFFER
@app.route('/obter_produto/<int:id>')
def obter_produto(id):
    # Usuário solicita obter o produto — cria um pedido e marca como 'Aguardando Liberação'
    email = session.get('usuarioLogado')
    if not email:
        flash("Você precisa estar logado para obter um produto.", "danger")
        return redirect(url_for('login_usuario'))

    usuario = u.buscarEmail(email)
    produto = p.buscarID(id)
    if not produto:
        flash("Produto não encontrado.", "danger")
        return redirect(url_for('principal'))

    # Impede o usuário de obter o próprio produto
    if produto.id_doador == usuario.id:
        flash("Você não pode obter seu próprio produto.", "danger")
        return redirect(url_for('principal'))

    # só permite solicitar se estiver disponível
    if produto.status != 'Disponível':
        flash("Esse produto já está em processo de obtenção ou foi obtido.", "danger")
        return redirect(url_for('principal'))

    # Verifica se já existe pedido para esse produto
    pedido_existente = pedidos_dao.buscar_por_produto(produto.id)
    if pedido_existente:
        flash("Alguém já solicitou este produto. Aguarde a liberação do administrador.", "danger")
        return redirect(url_for('principal'))

    # cria pedido persistente
    novo_pedido = PedidoObter(id_usuario=usuario.id, id_produto=produto.id)
    pedidos_dao.adicionar(novo_pedido)

    # marca como aguardando (mantendo comportamento antigo)
    p.alterar_status(produto, 'Aguardando Liberação')

    # Remove o produto da lista de interesses de todos os usuários (como já fazia)
    interesses = mi.exibirTudo()
    for interesse in interesses:
        if interesse.id_produto == produto.id:
            mi.excluir(interesse)

    flash('Pedido enviado. O produto aparecerá em Produtos Obtidos após liberação pelo administrador.', 'success')
    return redirect(url_for('principal'))

# Produtos Obtidos - RAYSSA & JENIFFER
@app.route('/produtos_obtidos')
def produtos_obtidos():
    email = session.get('usuarioLogado')
    if not email:
        flash("Você precisa estar logado para acessar esta página.", "danger")
        return redirect(url_for('login_usuario'))

    usuario = u.buscarEmail(email)
    # Busca registros em ProdutosObtidos relacionados ao usuário
    obtidos = obtidos_dao.exibirPorUsuario(usuario)

    # Notificar itens não notificados e marcar
    for reg in obtidos:
        if not reg.notificado:
            prod = p.buscarID(reg.id_produto)
            flash(f"Seu pedido pelo produto '{prod.nome}' foi aprovado! Ele está em Produtos Obtidos.", "success")
            obtidos_dao.marcar_notificado(reg)

    # buscar detalhes dos produtos para renderizar na página
    produtos_lista = [p.buscarID(reg.id_produto) for reg in obtidos]

    return render_template("Produto/produtos_obtidos.html", produtos=produtos_lista)


@app.route('/produtos_json')
def produtos_json():
    try:
        email = session.get('usuarioLogado')
        usuario = u.buscarEmail(email) if email else None

        produtos = p.exibir_disponiveis()

        # Remove produtos do próprio usuário
        if usuario:
            produtos = [prod for prod in produtos if prod.id_doador != usuario.id]

        produtos_list = []
        for produto in produtos:
            produtos_list.append({
                'id': produto.id,
                'nome': produto.nome,
                'descricao': produto.descricao,
                'tamanho': produto.tamanho,
                'categorias': produto.categorias,
                'cor': produto.cor,
                'marca': produto.marca,
                'imagem': produto.imagem,
                'status': produto.status,
                'aprovado': produto.aprovado
            })
        return jsonify(produtos_list)
    except Exception as e:
        print(f"Erro na rota /produtos_json: {e}")
        return jsonify({'error': 'Erro interno do servidor'}), 500
#---------------------------------------------------------------------------------------------------------------

# ---------------------------------- ADMIN ---------------------------------------------------------------------
# -- Admin - ANDERSON & DOUGLAS
app.secret_key = 'uma_chave_secreta_aleatoria_2025'

# Credenciais de teste
ADMIN_EMAIL = 'admin@conectabox.com'
ADMIN_PASSWORD_HASH = generate_password_hash('senha123', method='pbkdf2:sha256')


def mask_email(info, visible_digits=4):
    """Mascara email, mostrando apenas os primeiros dígitos."""
    if len(info) <= visible_digits:
        return info
    return info[:visible_digits] + '*' * (len(info) - visible_digits)

def mask_phone(info, visible_digits=4):
    """Mascara telefone, mostrando apenas os últimos dígitos."""
    if len(info) <= visible_digits:
        return info
    return '*' * (len(info) - visible_digits) + info[-visible_digits:]

@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        if email == ADMIN_EMAIL and check_password_hash(ADMIN_PASSWORD_HASH, password):
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            return render_template('Admin/admin_login.html', error='Credenciais inválidas')
    return render_template('Admin/admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    # Dashboard focado em produtos e mensagens
    produtos = p.buscar_pendentes_aprovacao()
    return render_template('Admin/admin_dashboard.html', produtos=produtos, messages=messages)

@app.route('/admin/site')
def admin_site():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    usuarios_reais = u.exibirTudo()
    produtos_reais = p.exibirTudo()
    obtidos_reais = obtidos_dao.exibirTudo()
    masked_users = []
    for user in usuarios_reais:
        masked_users.append({
            'id': user.id,
            'name': user.nome,
            'email': mask_email(user.email, 4),
            'phone': 'N/A',  # Não temos telefone na tabela
            'posts': [],  # Não temos posts na tabela
            'bloqueado': user.bloqueado
        })
    obtidos_list = []
    for obtido in obtidos_reais:
        usuario = u.buscarID(obtido.id_usuario)
        produto = p.buscarID(obtido.id_produto)
        obtidos_list.append({
            'id': obtido.id,
            'usuario_nome': usuario.nome if usuario else 'Desconhecido',
            'produto_nome': produto.nome if produto else 'Desconhecido',
            'data_obtencao': obtido.data_obtencao.strftime('%d/%m/%Y %H:%M:%S') if obtido.data_obtencao else 'N/A'
        })
    return render_template('Admin/admin_site.html', produtos=produtos_reais, users=masked_users, obtidos=obtidos_list)

@app.route('/admin/produtos_obtidos')
def admin_produtos_obtidos():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    obtidos_reais = obtidos_dao.exibirTudo()
    obtidos_list = []
    for obtido in obtidos_reais:
        usuario = u.buscarID(obtido.id_usuario)
        produto = p.buscarID(obtido.id_produto)
        obtidos_list.append({
            'id': obtido.id,
            'usuario_nome': usuario.nome if usuario else 'Desconhecido',
            'produto_nome': produto.nome if produto else 'Desconhecido',
            'data_obtencao': obtido.data_obtencao.strftime('%d/%m/%Y %H:%M:%S') if obtido.data_obtencao else 'N/A'
        })
    return render_template('Admin/admin_produtos_obtidos.html', obtidos=obtidos_list)

@app.route('/admin/update_status', methods=['POST'])
def update_status():
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Não autorizado'}), 403
    data = request.get_json()
    donation_id = data.get('id')
    new_status = data.get('status')
    donation = next((d for d in donations if d['id'] == donation_id), None)
    if donation:
        donation['status'] = new_status
        if new_status == 'Aceito' and donation['chosen_by']:
            user = next((u for u in users if u['id'] == donation['chosen_by']), None)
            if user:
                message = f"Olá {user['name']}, o produto '{donation['category']}' que você escolheu está pronto para retirada."
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                messages.append({'to': user['id'], 'content': message, 'timestamp': timestamp})
        return jsonify({'success': True})
    return jsonify({'error': 'Produto não encontrado'}), 404

@app.route('/admin/remove_donation', methods=['POST'])
def remove_donation():
    global donations
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    donation_id = int(request.form.get('id'))
    donation = next((d for d in donations if d['id'] == donation_id), None)
    if donation:
        if donation['status'] == 'Pendente':
            # Redirecionar com erro
            return redirect(url_for('admin_dashboard') + '?error=Não é possível remover produtos com status Pendente')
        donations = [d for d in donations if d['id'] != donation_id]
        return redirect(url_for('admin_dashboard'))
    return redirect(url_for('admin_dashboard') + '?error=Produto não encontrado')

@app.route('/admin/send_message', methods=['POST'])
def send_message():
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Não autorizado'}), 403
    data = request.get_json()
    user_id = data.get('user_id')
    content = data.get('content')
    user = next((u for u in users if u['id'] == user_id), None)
    if user:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        messages.append({'to': user_id, 'content': content, 'timestamp': timestamp})
        return jsonify({'success': True})
    return jsonify({'error': 'Usuário não encontrado'}), 404

@app.route('/admin/manage_users', methods=['GET', 'POST'])
def manage_users():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    if request.method == 'POST':
        user_id = int(request.form.get('user_id'))
        action = request.form.get('action')
        usuario = u.buscarID(user_id)
        if usuario:
            if action == 'delete':
                session.pop('usuarioLogado', None)
                u.excluir(usuario)
                flash(f'Usuário {usuario.nome} excluído com sucesso.', 'success')
            elif action == 'block':
                u.bloquear_usuario(usuario)
                flash(f'Usuário {usuario.nome} bloqueado.', 'danger')
            elif action == 'unblock':
                u.desbloquear_usuario(usuario)
                flash(f'Usuário {usuario.nome} desbloqueado.', 'success')
        return redirect(url_for('manage_users'))
    usuarios_reais = u.exibirTudo()
    masked_users = []
    for user in usuarios_reais:
        masked_users.append({
            'id': user.id,
            'name': user.nome,
            'email': mask_email(user.email, 4),
            'phone': 'N/A',
            'posts': [],
            'bloqueado': user.bloqueado
        })
    return render_template('Admin/admin_manage_users.html', users=masked_users)

@app.route('/admin/users_json')
def users_json():
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Não autorizado'}), 403
    usuarios_reais = u.exibirTudo()
    masked_users = []
    for user in usuarios_reais:
        masked_users.append({
            'id': user.id,
            'name': user.nome,
            'email': mask_email(user.email, 4),
            'phone': 'N/A',
            'posts': [],
            'bloqueado': user.bloqueado
        })
    return jsonify(masked_users)

@app.route('/admin/manage_posts', methods=['GET', 'POST'])
def admin_manage_posts():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    if request.method == 'POST':
        post_id = int(request.form.get('post_id'))
        action = request.form.get('action')
        produto = p.buscarID(post_id)
        if produto:
            if action == 'remove':
                produto = p.buscarID(post_id)
                #-----------------------------Apagar imagem--------------------------------
                if produto.imagem:
                    imagem_path = os.path.join(app.config["UPLOAD_FOLDER"], produto.imagem)
                    if os.path.exists(imagem_path):
                        os.remove(imagem_path)
                #--------------------------------------------------------------------------
                p.excluir(produto)
                flash(f'Produto {produto.nome} removido.', 'danger')
            elif action == 'approve':
                if produto.status == 'Aguardando Liberação':
                    # Perform release logic
                    p.alterar_status(produto, 'Liberado')
                    pedido = pedidos_dao.buscar_por_produto(produto.id)
                    if pedido:
                        novo_obtido = ProdutosObtidos(id_usuario=pedido.id_usuario, id_produto=produto.id)
                        obtidos_dao.adicionar(novo_obtido)
                        pedidos_dao.excluir(pedido)
                    flash(f'Produto {produto.nome} liberado com sucesso.', 'success')
                elif not produto.aprovado:
                    p.aprovar_produto(produto)
                    flash(f'Produto {produto.nome} aprovado.', 'success')
                else:
                    flash(f'Produto {produto.nome} já está aprovado.', 'info')
            elif action == 'reject':
                #-----------------------------Apagar imagem--------------------------------
                if produto.imagem:
                    imagem_path = os.path.join(app.config["UPLOAD_FOLDER"], produto.imagem)
                    if os.path.exists(imagem_path):
                        os.remove(imagem_path)
                #--------------------------------------------------------------------------
                p.rejeitar_produto(produto)
                p.excluir(produto)
                flash(f'Produto {produto.nome} rejeitado.', 'danger')
        return redirect(url_for('manage_posts'))
    produtos_pendentes = p.buscar_pendentes_aprovacao()
    produtos_aguardando = p.buscar_por_status('Aguardando Liberação')
    posts = produtos_pendentes + produtos_aguardando
    obtidos_reais = obtidos_dao.exibirTudo()
    obtidos_list = []
    for obtido in obtidos_reais:
        usuario = u.buscarID(obtido.id_usuario)
        produto = p.buscarID(obtido.id_produto)
        obtidos_list.append({
            'id': obtido.id,
            'usuario_nome': usuario.nome if usuario else 'Desconhecido',
            'produto_nome': produto.nome if produto else 'Desconhecido',
            'data_obtencao': obtido.data_obtencao.strftime('%d/%m/%Y %H:%M:%S') if obtido.data_obtencao else 'N/A'
        })
    return render_template('Admin/admin_manage_posts.html', posts=posts, obtidos=obtidos_list)


# Ver produtos pendentes - RAYSSA & JENIFFER
@app.route('/admin/liberacoes_pendentes')
def liberacoes_pendentes():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    # busca produtos aguardando liberação
    produtos = p.buscar_por_status('Aguardando Liberação')
    return render_template('Admin/liberacoes_pendentes.html', produtos=produtos)


# Liberar produtos pendentes - RAYSSA & JENIFFER
@app.route('/admin/liberar_produto/<int:id>', methods=['POST'])
def liberar_produto(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))

    produto = p.buscarID(id)
    if not produto:
        flash('Produto não encontrado.', 'danger')
        return redirect(url_for('liberacoes_pendentes'))

    # buscar pedido relacionado
    pedido = pedidos_dao.buscar_por_produto(produto.id)

    # marca como liberado
    p.alterar_status(produto, 'Liberado')

    # se houver um pedido, registrar em ProdutosObtidos para o usuário solicitante
    if pedido:
        novo_obtido = ProdutosObtidos(id_usuario=pedido.id_usuario, id_produto=produto.id)
        obtidos_dao.adicionar(novo_obtido)
        # remover o pedido
        pedidos_dao.excluir(pedido)

    # opcional: notificar o dono via lista messages (como já fazia)
    try:
        dono = u.buscarID(produto.id_doador)
        if dono:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            messages.append({'to': dono.email, 'content': f"Produto '{produto.nome}' liberado. Confira em Produtos Obtidos.", 'timestamp': timestamp})
    except Exception:
        pass

    flash(f"Produto '{produto.nome}' liberado com sucesso.", 'success')
    return redirect(url_for('liberacoes_pendentes'))



if __name__ == '__main__':
        app.run(debug=True, host='0.0.0.0', port=5000)
