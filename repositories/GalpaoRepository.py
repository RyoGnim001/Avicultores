from helpers.database import get_conn

class GalpaoRepository():
    def getById(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_galpao WHERE id=%s;"
        cursor.execute(stmt, (id, ))
        row = cursor.fetchone()
        return row
    
    def getAll(self):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "SELECT * FROM tb_galpao;"
        cursor.execute(stmt)
        rows = cursor.fetchall()
        return rows
    
    def add(self, avicolaData):
        conn = get_conn()
        cursor = conn.cursor()
        stmt = "INSERT INTO tb_galpao(codigo, area_m2, aviario_id) VALUES(%s, %s, %s, %s);"
        cursor.execute(stmt, (avicolaData["codigo"], avicolaData["area_m2"], avicolaData["aviario_id"]))
        id = cursor.lastrowid
        avicolaData["id"] = id
        conn.commit()

    def update(self, id, avicolaData):
        conn = get_conn()
        cursor = conn.cursor()
        row = self.getById(id)
        if row is not None:
            stmt = "UPDATE tb_galpao SET codigo=%s, area_m2=%s, aviario_id=%s=%s WHERE id=%s;"
            cursor.execute(stmt, (avicolaData["codigo"], avicolaData["area_m2"], avicolaData["aviario_id"], id))
            conn.commit()
            return True
        return False
    
    def delete(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        row  = self.getById(id)
        if row is not None:
            stmt = "DELETE FROM tb_galpao WHERE id=%s;"
            cursor.execute(stmt, (id, ))
            conn.commit()
            return True
        return False