from models.Avicola import Avicola, AvicolaSchema
from repositories.AvicolaRepository import AvicolaRepository

class AvicolaService():
    def __init__(self):
        self.avicolaRepository = AvicolaRepository()

    def getById(self, id):
        avicola = None
        row = self.avicolaRepository.getById(id)
        if row is not None:
            id = row[0]
            nome = row[1]
            endereco = row[2]
            telefone = row[3]
            avicultor_id = row[4]
            avicola = Avicola(id, nome, endereco, telefone, avicultor_id)
        return avicola
    
    def getAll(self):
        rows = self.avicolaRepository.getAll()
        lista_avicultores = [Avicola(id=row[0], nome=row[1], endereco=row[2], telefone=row[3], avicultor_id=row[4]).toDict() for row in rows]
        return lista_avicultores
    
    def add(self, requisicao):
        avicolaSchema = AvicolaSchema()
        avicolaData = avicolaSchema.load(requisicao)
        self.avicolaRepository.add(avicolaData)

    def update(self, id, requisicao):
        avicolaSchema = AvicolaSchema()
        avicolaData = avicolaSchema.load(requisicao)
        return self.avicolaRepository.update(id, avicolaData)
        
    def delete(self, id):
        return self.avicolaRepository.delete(id)