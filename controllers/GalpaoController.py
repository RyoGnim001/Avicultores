from flask import Blueprint
import sqlite3
from flask import request, jsonify
from marshmallow import ValidationError

from services.GalpaoService import GalpaoService
from helpers.database import get_conn
from helpers.logger import logger

galpao_bp = Blueprint('galpao', __name__, url_prefix='/galpoes')

galpaoService = GalpaoService()

@galpao_bp.route('/<int:id>')
def getByIdGalpao(id: int):
    galpao = None
    try:
        galpao = galpaoService.getById(id)
        if galpao is None:
            return {"mensagem": "O galpão não foi encontrado"}, 404
    except sqlite3.Error as e:
        logger.error(e)
    return galpao.toDict(), 200

@galpao_bp.get("/")
def getGalpoes():
    galpoes = []
    try:
        galpoes = galpaoService.getAll()
    except sqlite3.Error as e:
        logger.error(e)
    return galpoes, 200

@galpao_bp.post("/")
def postGalpao():
    requisicao = request.get_json()
    try:
        galpaoService.add(requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    return requisicao, 200

@galpao_bp.put("/<int:id>")
def putGalpao(id):
    requisicao = request.get_json()
    service = False
    try:
        service = galpaoService.update(id, requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    if service:
        return requisicao, 200
    else:
        return {"mensagem":"Galpão não encontrado"}, 404

@galpao_bp.delete("/<int:id>")
def deletegalpoes(id: int):
    try:
        service = galpaoService.delete(id)
    except sqlite3.Error as e:
        logger.error(e)
    if service:
        return {"mensagem":"Galpão deletado com sucesso"}, 200
    else:
        return {"mensagem":"Galpão não encontrado"}, 404