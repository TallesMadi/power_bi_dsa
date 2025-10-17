import sqlite3

DB_PATH = R"C:\power_bi_dsa\cap_15\database_sql\db_dsa_cap15.db"

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("SELECT DISTINCT segmento FROM TB_DSA_CLIENTES")

for row in cur.fetchall():
    print(row)

con.close()
