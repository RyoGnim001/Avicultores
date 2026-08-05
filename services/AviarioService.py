from models.Aviario import Aviario, AviarioSchema
from repositories.AviarioRepository import AviarioRepository

class AviarioService():
    def __init__(self):
        self.aviarioRepository = AviarioRepository()

    def getById(self, id):
        aviario = None
        row = self.aviarioRepository.getById(id)
        if row is not None:
            id = row[0]
            nome = row[1]
            capacidade = row[2]
            tipo = row[3]
            avicola_id = row[4]
            aviario = Aviario(id, nome, capacidade, tipo, avicola_id)
        return aviario
    
    def getAll(self):
        rows = self.aviarioRepository.getAll()
        lista_avicultores = [Aviario(id=row[0], nome=row[1], capacidade=row[2], tipo=row[3], avicola_id=row[4]).toDict() for row in rows]
        return lista_avicultores
    
    def add(self, requisicao):
        aviarioSchema = AviarioSchema()
        aviarioData = aviarioSchema.load(requisicao)
        self.aviarioRepository.add(aviarioData)

    def update(self, id, requisicao):
        aviarioSchema = AviarioSchema()
        aviarioData = aviarioSchema.load(requisicao)
        return self.aviarioRepository.update(id, aviarioData)
        
    def delete(self, id):
        return self.aviarioRepository.delete(id)