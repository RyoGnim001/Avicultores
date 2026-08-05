CREATE TABLE IF NOT EXISTS tb_avicultor(
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    nascimento DATE NOT NULL,
    cpf VARCHAR(11) NOT NULL UNIQUE,
    caf VARCHAR(10) NOT NULL
);

CREATE TABLE IF NOT EXISTS tb_avicola (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    endereco TEXT NOT NULL,
    telefone VARCHAR(20),
    avicultor_id INTEGER NOT NULL,
    FOREIGN KEY (avicultor_id) REFERENCES tb_avicultor(id)
);

CREATE TABLE IF NOT EXISTS tb_aviario (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    capacidade INTEGER NOT NULL,
    tipo TEXT,
    avicola_id INTEGER NOT NULL,
    FOREIGN KEY (avicola_id) REFERENCES tb_avicola(id)
);

CREATE TABLE IF NOT EXISTS tb_galpao (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(20) NOT NULL,
    area_m2 DECIMAL(10,2),
    aviario_id INTEGER NOT NULL,
    FOREIGN KEY (aviario_id) REFERENCES tb_aviario(id)
);