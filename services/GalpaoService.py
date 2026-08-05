from models.Galpao import Galpao, GalpaoSchema
from repositories.GalpaoRepository import GalpaoRepository


class GalpaoService():
    def __init__(self):
        self.galpaoRepository = GalpaoRepository()

    def getById(self, id):
        galpao = None
        row = self.galpaoRepository.getById(id)
        if row is not None:
            id = row[0]
            codigo = row[1]
            area_m2 = row[2]
            aviario_id = row[3]
            galpao = Galpao(id, codigo, area_m2, aviario_id)
        return galpao
    
    def getAll(self):
        rows = self.galpaoRepository.getAll()
        lista_avicultores = [Galpao(id=row[0], codigo=row[1], area_m2=row[2], aviario_id=row[3]).toDict() for row in rows]
        return lista_avicultores
    
    def add(self, requisicao):
        galpaoSchema = GalpaoSchema()
        aviarioData = galpaoSchema.load(requisicao)
        self.galpaoRepository.add(aviarioData)

    def update(self, id, requisicao):
        galpaoSchema = GalpaoSchema()
        aviarioData = galpaoSchema.load(requisicao)
        return self.galpaoRepository.update(id, aviarioData)
        
    def delete(self, id):
        return self.galpaoRepository.delete(id)