#Aula 15

from flask import Blueprint, jsonify, request, session
from dao.evento_dao import EventoDAO
from models.evento import Evento

api_bp = Blueprint("api", __name__, url_prefix="/api")

@api_bp.before_request
def exigir_login():
   if not session.get("usuario_id"):
      return jsonify({"erro": "Autentificacao necessaria."}), 401

# Rota buscar evento por ID para buscar e conferir
@api_bp.route("/eventos/<int:id>", methods=["GET"])
def buscar_evento_por_id(id):
   evento = EventoDAO.buscar_por_id(id)

   if not evento:
      return jsonify({"erro": "Evento nao encontrado."}), 404

   return jsonify(evento.para_dicionario())

#Rota substituir evento por ID para atualizar
@api_bp.route("/eventos/<int:id>", methods=["PUT"])
def substituir_evento_por_id(id):
   evento = EventoDAO.buscar_por_id(id)

   if not evento:
      return jsonify({"erro": "Evento nao encontrado."}), 404

   dados = request.get_json()

   if not dados.get("nome") or not dados.get("data"):
      return jsonify({"erro": "Nome e data sao obrigatorios."}), 400
   
   EventoDAO.substituir(evento, dados["nome"], dados["data"], 
                        dados.get("local"), dados.get("vagas"))

   return jsonify(evento.para_dicionario())

# Rota deletar evento por ID
@evento_bp.route("/api/eventos/<int:id>", methods=["DELETE"])
def excluir(id):
    # Verifica se está logado e se é admin
    if session.get("usuario_perfil") != "admin":
        return jsonify({"erro": "Acesso negado. Apenas administradores podem excluir eventos."}), 403

    evento = EventoDAO.buscar_por_id(id)
    if not evento:
        return jsonify({"erro": "Evento não encontrado."}), 404

    EventoDAO.excluir(evento)
    return "", 204
