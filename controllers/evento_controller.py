from flask import (flash, request, session, redirect,
                   url_for, render_template, Blueprint, abort)
from functools import wraps
from dao.evento_dao import EventoDAO
from models.evento import Evento
from controllers.auth_controller import obter_usuario_logado
from extensions import db
from flask import jsonify

evento_bp = Blueprint('eventos', __name__)

@evento_bp.before_request
def exigir_login():
    if 'usuario_id' not in session:
        if '/api/' in request.path:
            return jsonify({"erro": "Não autorizado"}), 401
        #Usuario não logado, redireciona para a página de login
        flash("Você precisa estar logado para acessar esta página.")
        return redirect(url_for('autenticacao.login'))

# Contador de visitas

contador = { "total": 0 }

# Funcoes auxiliares
    
def converter_vagas_para_inteiro(texto):
    texto = texto.strip()
    return int(texto) if texto.isdigit() else None

# Rotas

@evento_bp.route("/", methods=["GET", "POST"])
def index():
    session["visitas"] = session.get("visitas", 0) + 1
    contador["total"] += 1
    if request.method == "POST":
        evento = Evento(
            nome=request.form["nome"],
            data=request.form["data"],
            local=request.form["local"],
            vagas=converter_vagas_para_inteiro(request.form["vagas"])
        )
        EventoDAO.salvar(evento)
        flash("Evento cadastrado com sucesso!")
        resposta = redirect(url_for("eventos.index"))
        resposta.set_cookie("exibicao", "compacta", max_age=3600)
        return resposta

    return render_template(
        "index.html",
        eventos=EventoDAO.listar(),
        usuario_logado=obter_usuario_logado(),
        visitas=session["visitas"],
        total=contador["total"] 
    )

# UPDATE 
@evento_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    evento = EventoDAO.buscar_por_id(id)
    if evento is None:          # id inexistente -> pagina 404
        abort(404)

    if request.method == "POST":
        EventoDAO.atualizar(
            evento,
            nome=request.form["nome"],
            data=request.form["data"],
            local=request.form["local"],
            vagas=converter_vagas_para_inteiro(request.form["vagas"]),
        )
        flash("Evento atualizado com sucesso!")
        # "eventos.index" = nome do Blueprint + nome da funcao da rota
        return redirect(url_for("eventos.index"))
    return render_template("editar.html", evento=evento)

# Somente POST: excluir altera dados, entao nunca deve ser feito por link (GET).
@evento_bp.route("/deletar/<int:id>", methods=["POST"])
def deletar(id):
    # Verifica se é admin
    if session.get("usuario_perfil") != "admin":
        flash("Acesso negado. Apenas administradores podem excluir eventos.", "error")
        return redirect(url_for("eventos.index"))
    evento = EventoDAO.buscar_por_id(id)
    if evento is None:
        abort(404)

    EventoDAO.deletar(evento)
    flash("Evento excluído com sucesso!")
    return redirect(url_for("eventos.index"))

# Route entrar sessão

@evento_bp.route("/entrar", methods=["GET", "POST"])
def entrar():
    if request.method == "POST":
        session["nome"] = request.form["nome"] #nome visitante gravado
        flash("Olá, " + session["nome"] + ", você entrou no sistema!" )
        return redirect(url_for("eventos.index"))
    return render_template("login.html", usuario=session.get("nome", "Visitante"))


# Route sair sessão
@evento_bp.route("/sair", methods=["POST"])
def sair():
    session.pop("nome", None) #remove nome da sessão
    session.clear()
    flash("Você saiu do sistema!")
    return redirect(url_for("eventos.index")) 

# Rotas Jsonify

#Rota para listar eventos em formato JSON

@evento_bp.route("/api/eventos", methods = ["GET"])
def listar_eventos_json():
    lista = []

    for evento in EventoDAO.listar():
        lista.append(evento.para_dicionario())
    return jsonify(lista)

#Rota POST para criar evento em formato JSON

@evento_bp.route("/api/eventos", methods = ["POST"])
def api_cadastrar():
    dados = request.get_json()
    #Validar os dados recebidos e apontar lacunas
    if not dados.get("nome") or not dados.get("data") or not dados.get("local") or not dados.get("vagas"):
        return jsonify({"erro": "Dados incompletos"}), 400
    
    evento = Evento(
        nome=dados["nome"],
        data=dados["data"],
        local=dados["local"],
        vagas=dados["vagas"]
    )
    EventoDAO.salvar(evento)
    return jsonify(evento.para_dicionario()), 201
