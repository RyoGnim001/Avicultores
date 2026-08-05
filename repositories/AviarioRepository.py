from helpers.database import get_conn

class AviarioRepository():
    def getById(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_aviario WHERE id=%s;"
        cursor.execute(stmt, (id, ))
        row = cursor.fetchone()
        return row
    
    def getAll(self):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_aviario;"
        cursor.execute(stmt)
        rows = cursor.fetchall()
        return rows
    
    def add(self, aviarioData):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "INSERT INTO tb_aviario(nome, capacidade, tipo, avicola_id) VALUES(%s, %s, %s, %s);"
        cursor.execute(stmt, (aviarioData["nome"], aviarioData["capacidade"], aviarioData["tipo"], aviarioData["avicola_id"]))
        id = cursor.lastrowid
        aviarioData["id"] = id
        conn.commit()

    def update(self, id, aviarioData):
        conn = get_conn()
        cursor = conn.cursor()
        row = self.getById(id)
        if row is not None:
            stmt = "UPDATE tb_aviario SET nome=%s, capacidade=%s, tipo=%s, avicola_id=%s WHERE id=%s;"
            cursor.execute(stmt, (aviarioData["nome"], aviarioData["capacidade"], aviarioData["tipo"], aviarioData["avicola_id"], id))
            conn.commit()
            return True
        return False
    
    def delete(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        row  = self.getById(id)
        if row is not None:
            stmt = "DELETE FROM tb_aviario WHERE id=%s;"
            cursor.execute(stmt, (id, ))
            conn.commit()
            return True
        return False