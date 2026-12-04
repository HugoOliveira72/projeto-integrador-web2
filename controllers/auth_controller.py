from flask import (session, Blueprint, render_template, request, redirect,
                   url_for, flash)
from dao.usuario_dao import UsuarioDAO
from werkzeug.security import check_password_hash, generate_password_hash
from models.usuario import Usuario

#senha_hash = generate_password_hash("minha_senha_secreta")
#confirmar_senha = check_password_hash(senha_hash, "minha_senha_secreta") retorna True

autenticacao_bp = Blueprint("autenticacao", __name__)


def obter_usuario_logado():
    """Retorna os dados do usuário logado a partir da sessão (ou None)."""
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return None
    return {
        "id": usuario_id,
        "nome": session.get("usuario_nome"),
        "email": session.get("usuario_email"),
        "perfil": session.get("usuario_perfil"),
    }


@autenticacao_bp.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        senha = request.form["senha"]
        nome = request.form["nome"].strip()

        if UsuarioDAO.buscar_usuario_por_email(email):
            flash("Email já cadastrado. Por favor, use outro email.", "error")
            return render_template("cadastro.html")

        usuario = Usuario(
            nome=nome,
            email=email,
            senha_hash=generate_password_hash(senha),
            perfil="comum",
        )
        UsuarioDAO.salvar(usuario)

        flash("Cadastro realizado com sucesso! Faça login para continuar.", "success")
        return redirect(url_for("autenticacao.login"))

    return render_template("cadastro.html")


@autenticacao_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        senha = request.form["senha"]
        if autenticar_usuario(email, senha):
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for("eventos.index"))
        flash("Email ou senha incorretos. Por favor, tente novamente.", "error")

    return render_template("login.html")


@autenticacao_bp.route("/sair", methods=["POST", "GET"])
def sair():
    session.clear()
    flash("Você saiu do sistema!", "success")
    return redirect(url_for("autenticacao.login"))


def autenticar_usuario(email, password):
    usuario = UsuarioDAO.buscar_usuario_por_email(email)
    if usuario and check_password_hash(usuario.senha_hash, password):
        session["usuario_id"] = usuario.id
        session["usuario_nome"] = usuario.nome
        session["usuario_email"] = usuario.email
        session["usuario_perfil"] = usuario.perfil
        session["nome"] = usuario.nome            # Salva o nome para a saudação
        return True
    return False