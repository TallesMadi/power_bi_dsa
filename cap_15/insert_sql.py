import sqlite3

DB_PATH = R"C:\power_bi_dsa\cap_15\database_sql\db_dsa_cap15.db"

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""INSERT INTO TB_DSA_CLIENTES (
            ID_Cliente,
            Nome_Cliente,
            Cidade,
            Estado,
            Pais,
            Regiao,
            Mercado,
            Segmento
        )
        VALUES (
            'FAG123',
            'Robert',
            'Xique-Xique',
            'Bahia',
            'Brasil',
            'Nordeste',
            'Ações',
            'Tecnologia'
        )
""")


for row in cur.fetchall():
    print(row)

con.close()
