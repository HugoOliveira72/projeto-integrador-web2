#Aula 15

#api_bp = Blueprint("api", __name__, url_prefix="/api")

#@api_bp.before_request
#def exigir_login():
#   if not session.get("usuario_id"):
#      return jsonify({"erro": "Autentificacao necessaria."}), 401
