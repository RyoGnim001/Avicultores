from helpers.database import get_conn

class AvicolaRepository():
    def getById(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_avicola WHERE id=%s;"
        cursor.execute(stmt, (id, ))
        row = cursor.fetchone()
        return row
    
    def getAll(self):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_avicola;"
        cursor.execute(stmt)
        rows = cursor.fetchall()
        return rows
    
    def add(self, avicolaData):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "INSERT INTO tb_avicola(nome, endereco, telefone, avicultor_id) VALUES(%s, %s, %s, %s);"
        cursor.execute(stmt, (avicolaData["nome"], avicolaData["endereco"], avicolaData["telefone"], avicolaData["avicultor_id"]))
        id = cursor.lastrowid
        avicolaData["id"] = id
        conn.commit()

    def update(self, id, avicolaData):
        conn = get_conn()
        cursor = conn.cursor()
        row = self.getById(id)
        if row is not None:
            stmt = "UPDATE tb_avicola SET nome=%s, endereco=%s, telefone=%s, avicultor_id=%s WHERE id=%s;"
            cursor.execute(stmt, (avicolaData["nome"], avicolaData["endereco"], avicolaData["telefone"], avicolaData["avicultor_id"], id))
            conn.commit()
            return True
        return False
    
    def delete(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        row  = self.getById(id)
        if row is not None:
            stmt = "DELETE FROM tb_avicola WHERE id=%s;"
            cursor.execute(stmt, (id, ))
            conn.commit()
            return True
        return False