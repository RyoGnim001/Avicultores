from flask import Blueprint
import sqlite3
from flask import request, jsonify
from marshmallow import ValidationError

from services.AvicultorService import AvicultorService
from helpers.logger import logger

avicultor_bp = Blueprint('avicultor', __name__, url_prefix='/avicultores')

avicultorService = AvicultorService()

@avicultor_bp.route('/<int:id>')
def getByIdAvicultor(id: int):
    avicultor = None
    try:
        avicultor = avicultorService.getById(id)
        if avicultor is None:
            return {"mensagem": "O avicultor não foi encontrado"}, 404
    except sqlite3.Error as e:
        logger.error(e)
    return avicultor.toDict(), 200

@avicultor_bp.get("/")
def getAvicultores():
    avicultores = []
    try:
        avicultores = avicultorService.getAll()
    except sqlite3.Error as e:
        logger.error(e)
    return avicultores, 200

@avicultor_bp.post("/")
def postAvicultor():
    requisicao = request.get_json()
    try:
        avicultorService.add(requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    return requisicao, 200

@avicultor_bp.put("/<int:id>")
def putAvicultor(id):
    requisicao = request.get_json()
    service = False
    try:
        service = avicultorService.update(id, requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    if service:
        return requisicao, 200
    else:
        return {"mensagem":"Avicultor não encontrado"}, 404

@avicultor_bp.delete("/<int:id>")
def deleteAvicultor(id: int):
    try:
        service = avicultorService.delete(id)
    except sqlite3.Error as e:
        logger.error(e)
    if service:
        return {"mensagem":"Avicultor deletado com sucesso"}, 200
    else:
        return {"mensagem":"Avicultor não encontrado"}, 404