import sqlite3

DB_PATH = R"C:\power_bi_dsa\cap_15\database_sql\db_dsa_cap15.db"

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""SELECT 
                MIN(Valor_Venda), MAX(Valor_Venda), AVG(Valor_Venda), SUM(Valor_Venda), COUNT(Valor_Venda) 
            FROM 
                TB_DSA_VENDAS""")

for row in cur.fetchall():
    print(row)

con.close()
