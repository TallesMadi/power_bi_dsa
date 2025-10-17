import sqlite3

DB_PATH = R"C:\power_bi_dsa\cap_15\database_sql\db_dsa_cap15.db"

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""SELECT 
                Produto, 
                MIN(Valor_Venda) AS Menor_Valor,
                MAX(Valor_Venda) AS Valor_Maximo, 
                ROUND(AVG(Valor_Venda), 2) AS Valor_Medio, 
                ROUND(SUM(Valor_Venda), 2) AS Valor_Total, 
                COUNT(Valor_Venda) AS Total_Vendas 
            FROM 
                TB_DSA_VENDAS v, TB_DSA_PRODUTOS p, TB_DSA_PEDIDOS e
            WHERE 
                v.Produto = p.ID_Produto AND v.Pedido = e.ID_Pedido
            GROUP BY Produto, Ano
            ORDER BY Total_Vendas DESC
""")


for row in cur.fetchall():
    print(row)

con.close()
