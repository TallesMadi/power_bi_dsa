import sqlite3

DB_PATH = R"C:\power_bi_dsa\cap_15\database_sql\db_dsa_cap15.db"

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""
    UPDATE TB_DSA_CLIENTES
    SET Nome_Cliente = ?, Cidade = ?
    WHERE ID_Cliente = ?
""", ("Roberto Silva", "Salvador", "FAG123"))

con.commit()


for row in cur.fetchall():
    print(row)

con.close()
