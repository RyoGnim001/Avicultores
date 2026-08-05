from flask import Blueprint
import sqlite3
from flask import request, jsonify
from marshmallow import ValidationError

from helpers.logger import logger
from services.AvicolaService import AvicolaService

avicola_bp = Blueprint('avicola', __name__, url_prefix='/avicolas')

avicolaService = AvicolaService()

@avicola_bp.route('/<int:id>')
def getByIdAvicola(id: int):
    avicola = None
    try:
        avicola = avicolaService.getById(id)
        if avicola is None:
            return {"mensagem": "A avicola não foi encontrada"}, 404
    except sqlite3.Error as e:
        logger.error(e)
    return avicola.toDict(), 200

@avicola_bp.get("/")
def getAvicolas():
    avicolas = []
    try:
        avicolas = avicolaService.getAll()
    except sqlite3.Error as e:
        logger.error(e)
    return avicolas, 200

@avicola_bp.post("/")
def postAvicola():
    requisicao = request.get_json()
    try:
        avicolaService.add(requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    return requisicao, 200

@avicola_bp.put("/<int:id>")
def putAvicola(id):
    requisicao = request.get_json()
    service = False
    try:
        service = avicolaService.update(id, requisicao)
    except sqlite3.Error as e:
        logger.error(e)
    except ValidationError as err:
        return jsonify(err.messages), 400
    if service:
        return requisicao, 200
    else:
        return {"mensagem":"Avicola não encontrada"}, 404

@avicola_bp.delete("/<int:id>")
def deleteAvicola(id: int):
    try:
        service = avicolaService.delete(id)
    except sqlite3.Error as e:
        logger.error(e)
    if service:
        return {"mensagem":"Avicola deletada com sucesso"}, 200
    else:
        return {"mensagem":"Avicola não encontrada"}, 404