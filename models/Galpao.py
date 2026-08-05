from marshmallow import Schema, fields


class Galpao:
    def __init__(self, id, codigo, area_m2, aviario_id):
        self.id = id
        self.codigo = codigo
        self.area_m2 = area_m2
        self.aviario_id = aviario_id


    def toDict(self):
        return {
            "id": self.id,
            "codigo": self.codigo,
            "area_m2": self.area_m2,
            "aviario_id": self.aviario_id,
        }

class GalpaoSchema(Schema):
    codigo = fields.Str(required=True)
    area_m2 = fields.Float(required=True)
    aviario_id = fields.Int(required=True)