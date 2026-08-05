from repositories.AvicultorRepository import AvicultorRepository
from models.Avicultor import Avicultor, AvicultorSchema

class AvicultorService():
    def __init__(self):
        self.avicultorRepository = AvicultorRepository()

    def getById(self, id):
        avicultor = None
        row = self.avicultorRepository.getById(id)
        if row is not None:
            id = row[0]
            nome = row[1]
            nascimento = row[2]
            cpf = row[3]
            caf = row[4]
            avicultor = Avicultor(id, nome, nascimento, cpf, caf)
        return avicultor
    
    def getAll(self):
        rows = self.avicultorRepository.getAll()
        lista_avicultores = [Avicultor(id=row[0], nome=row[1], nascimento=row[2], cpf=row[3], caf=row[4]).toDict() for row in rows]
        return lista_avicultores
    
    def add(self, requisicao):
        avicultorSchema = AvicultorSchema()
        avicultorData = avicultorSchema.load(requisicao)
        self.avicultorRepository.add(avicultorData)

    def update(self, id, requisicao):
        avicultorSchema = AvicultorSchema()
        avicultorData = avicultorSchema.load(requisicao)
        return self.avicultorRepository.update(id, avicultorData)
        
    def delete(self, id):
        return self.avicultorRepository.delete(id)