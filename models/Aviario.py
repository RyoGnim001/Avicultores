from marshmallow import Schema, fields


class Aviario:
    def __init__(self, id, nome, capacidade, tipo, avicola_id):
        self.id = id
        self.nome = nome
        self.capacidade = capacidade
        self.tipo = tipo
        self.avicola_id = avicola_id

    def toDict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "capacidade": self.capacidade,
            "tipo": self.tipo,
            "avicola_id": self.avicola_id
        }

class AviarioSchema(Schema):
    nome = fields.Str(required=True)
    capacidade = fields.Int(required=True)
    tipo = fields.Str(required=True)
    avicola_id = fields.Int(required=True)