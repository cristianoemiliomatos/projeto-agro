from database.connect import connect

conexao = connect()
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS insumos (
        id_insumo INT PRIMARY KEY AUTO_INCREMENT,
        nome VARCHAR(100) NOT NULL,
        quantidade_p_recip DECIMAL(10,2) NOT NULL,
        preco DECIMAL(10,2) NOT NULL
    ) ENGINE=InnoDB
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS area (
        id INT PRIMARY KEY AUTO_INCREMENT,
        nome VARCHAR(100) NOT NULL,
        tamanho DECIMAL(10,2) NOT NULL,
        cultura VARCHAR(100) NOT NULL
    ) ENGINE=InnoDB
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS aplicacoes (
        id_aplicacao INT PRIMARY KEY AUTO_INCREMENT,
        id_insumo INT NOT NULL,
        id_area INT NOT NULL,

        FOREIGN KEY (id_insumo)
            REFERENCES insumos(id_insumo),

        FOREIGN KEY (id_area)
            REFERENCES area(id)
    ) ENGINE=InnoDB
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS admins (
        id INT PRIMARY KEY AUTO_INCREMENT,
        login VARCHAR(100) NOT NULL UNIQUE,
        senha_hash VARCHAR(255) NOT NULL
    ) ENGINE=InnoDB
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS historico (
        id INT PRIMARY KEY AUTO_INCREMENT,
        id_insumo INT NOT NULL,
        id_area INT NOT NULL,
        data DATE NOT NULL,
        cultura VARCHAR(100) NOT NULL,

        FOREIGN KEY (id_insumo)
            REFERENCES insumos(id_insumo),

        FOREIGN KEY (id_area)
            REFERENCES area(id)
    ) ENGINE=InnoDB
""")


conexao.commit()

cursor.close()
conexao.close()
