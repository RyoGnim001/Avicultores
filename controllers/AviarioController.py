from flask import Blueprint
import sqlite3
from flask import request, jsonify
from marshmallow import ValidationError

from services.AviarioService import AviarioService
from helpers.database import get_conn
from helpers.logger import logger

aviario_bp = Blueprint('aviario', __name__, url_prefix='/aviarios')

aviarioService = AviarioService()

@aviario_bp.route('/<int:id>')
def getByIdAviario(id: int):
    aviario = None
    try:
        aviario = aviarioService.getById(id)
        if aviario is None:
            return {"mensagem": "O aviario não foi encontrado"}, 404
    except sqlite3.Error as e:
        logger.error(e)
    return aviario.toDict(), 200

@aviario_bp.get("/")
def getAviarios():
    aviarios = []
    try:
        aviarios = aviarioService.getAll()
    except sqlite3.Error as e:
        logger.error(e)
    return aviarios, 200

@aviario_bp.post("/")
def postAviario():
    requisicao = request.get_json()
    try:
        aviarioService.add(requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    return requisicao, 200

@aviario_bp.put("/<int:id>")
def putAviario(id):
    requisicao = request.get_json()
    service = False
    try:
        service = aviarioService.update(id, requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    if service:
        return requisicao, 200
    else:
        return {"mensagem":"Aviario não encontrado"}, 404

@aviario_bp.delete("/<int:id>")
def deleteAviario(id: int):
    try:
        service = aviarioService.delete(id)
    except sqlite3.Error as e:
        logger.error(e)
    if service:
        return {"mensagem":"Aviario deletado com sucesso"}, 200
    else:
        return {"mensagem":"Aviario não encontrado"}, 404