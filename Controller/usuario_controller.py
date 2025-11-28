from flask import Blueprint, request, jsonify
import mysql.connector

class UsuarioModel:
    def __init__(self):
        self.conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="28092004",
            database="usuario"
        )
        self.cursor = self.conexao.cursor(dictionary=True)

    def criar_tabela(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario VARCHAR(100) UNIQUE NOT NULL,
                senha VARCHAR(255) NOT NULL
            )
        """)
        self.conexao.commit()

    def registrar(self, usuario, senha):
        sql = "INSERT INTO usuarios (usuario, senha) VALUES (%s, %s)"
        valores = (usuario, senha)
        self.cursor.execute(sql, valores)
        self.conexao.commit()

    def login(self, usuario, senha):
        sql = "SELECT * FROM usuarios WHERE usuario = %s AND senha = %s"
        valores = (usuario, senha)
        self.cursor.execute(sql, valores)
        return self.cursor.fetchone()

usuario_model = UsuarioModel()
usuario_model.criar_tabela()

usuario_bp = Blueprint("usuario_bp", __name__)

@usuario_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    usuario = data.get("usuario")
    senha = data.get("senha")
    user = usuario_model.login(usuario, senha)
    if user:
        return jsonify({"ok": True, "usuario": user})
    return jsonify({"ok": False})

@usuario_bp.route("/registrar", methods=["POST"])
def registrar():
    data = request.get_json()
    usuario = data.get("usuario")
    senha = data.get("senha")
    try:
        usuario_model.registrar(usuario, senha)
        return "Usuário registrado com sucesso!"
    except:
        return "Erro: usuário já existe.", 400
