from helpers.database import get_conn

class AvicultorRepository():
    def getById(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_avicultor WHERE id=%s;"
        cursor.execute(stmt, (id, ))
        row = cursor.fetchone()
        return row
    
    def getAll(self):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_avicultor;"
        cursor.execute(stmt)
        rows = cursor.fetchall()
        return rows
    
    def add(self, avicultorData):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "INSERT INTO tb_avicultor(nome, nascimento, cpf, caf) VALUES(%s, %s, %s, %s);"
        cursor.execute(stmt, (avicultorData["nome"], avicultorData["nascimento"], avicultorData["cpf"], avicultorData["caf"]))
        id = cursor.lastrowid
        avicultorData["id"] = id
        conn.commit()

    def update(self, id, avicultorData):
        conn = get_conn()
        cursor = conn.cursor()
        row = self.getById(id)
        if row is not None:
            stmt = "UPDATE tb_avicultor SET nome=%s, nascimento=%s, cpf=%s, caf=%s WHERE id=%s;"
            cursor.execute(stmt, (avicultorData["nome"], avicultorData["nascimento"], avicultorData["cpf"], avicultorData["caf"], id))
            conn.commit()
            return True
        return False
    
    def delete(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        row  = self.getById(id)
        if row is not None:
            stmt = "DELETE FROM tb_avicultor WHERE id=%s;"
            cursor.execute(stmt, (id, ))
            conn.commit()
            return True
        return False