from marshmallow import Schema, fields, validate

class Avicola():
    def __init__(self, id, nome, endereco, telefone, avicultor_id):
        self.id = id
        self.nome = nome
        self.endereco = endereco
        self.telefone = telefone
        self.avicultor_id = avicultor_id

    def toDict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "endereco": self.endereco,
            "telefone": self.telefone,
            "avicultor_id": self.avicultor_id
        }

class AvicolaSchema(Schema):
    nome = fields.Str(required=True)
    endereco = fields.Str(required=True)
    telefone = fields.Str(required=True, validate=validate.Length(max=11))
    avicultor_id = fields.Int(required=True)