from flask import Flask
from banco_dados.db_sqlite import db

def criar_app():

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dados.db"

    app.config["UPLOAD_FOLDER"] = './static/img'     #'.\\static\\img'

    db.init_app(app)

    app.secret_key = 'ConectaBox'

    with app.app_context():
        db.create_all()

    return app

