import sqlite3
import pandas as pd

from banco import criar_banco


# ============================================================
# CONFIGURAÇÃO
# ============================================================

criar_banco()

conexao = sqlite3.connect("dados.db")


# ============================================================
# EXERCÍCIO 01
# JOIN — Pedidos e clientes
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 01 — Mostrar pedidos e seus respectivos clientes")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        p.id_pedido,
        c.nome,
        p.data_pedido,
        p.status

    FROM pedidos p

    JOIN clientes c
        ON p.id_cliente = c.id_cliente
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 02
# JOIN — Pedido, cliente e itens
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 02 — Mostrar os itens de cada pedido e seu cliente")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        p.id_pedido,
        c.nome AS cliente,
        i.id_item,
        i.id_produto,
        i.quantidade

    FROM pedidos p

    JOIN clientes c
        ON p.id_cliente = c.id_cliente

    JOIN itens_pedido i
        ON i.id_pedido = p.id_pedido
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 03
# JOIN — Pedido, cliente, produto e item
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 03 — Mostrar cliente, pedido, produto, quantidade e preço")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        p.id_pedido,
        c.nome AS cliente,
        pr.nome AS produto,
        i.id_produto,
        i.quantidade,
        i.preco_unitario

    FROM pedidos p

    JOIN clientes c
        ON p.id_cliente = c.id_cliente

    JOIN itens_pedido i
        ON i.id_pedido = p.id_pedido

    JOIN produtos pr
        ON i.id_produto = pr.id_produto
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 04
# WHERE + AND
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 04 — Mostrar pedidos concluídos com itens acima de R$ 1.000")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        p.id_pedido,
        c.nome AS cliente,
        pr.nome AS produto,
        i.id_produto,
        i.quantidade,
        i.preco_unitario

    FROM pedidos p

    JOIN clientes c
        ON p.id_cliente = c.id_cliente

    JOIN itens_pedido i
        ON i.id_pedido = p.id_pedido

    JOIN produtos pr
        ON i.id_produto = pr.id_produto

    WHERE p.status = 'Concluído'
      AND i.preco_unitario > 1000
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 05
# ORDER BY
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 05 — Ordenar os produtos do mais caro para o mais barato")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        pr.nome AS produto,
        i.preco_unitario

    FROM itens_pedido i

    JOIN produtos pr
        ON i.id_produto = pr.id_produto

    ORDER BY i.preco_unitario DESC
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 06
# GROUP BY + SUM
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 06 — Quanto cada cliente gastou no total?")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        c.nome AS cliente,
        SUM(i.quantidade * i.preco_unitario) AS total_gasto

    FROM clientes c

    JOIN pedidos p
        ON c.id_cliente = p.id_cliente

    JOIN itens_pedido i
        ON p.id_pedido = i.id_pedido

    GROUP BY c.nome
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 07
# GROUP BY + HAVING
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 07 — Quais clientes gastaram mais de R$ 5.000?")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        c.nome AS cliente,
        SUM(i.quantidade * i.preco_unitario) AS total_gasto

    FROM clientes c

    JOIN pedidos p
        ON c.id_cliente = p.id_cliente

    JOIN itens_pedido i
        ON p.id_pedido = i.id_pedido

    GROUP BY c.nome

    HAVING total_gasto > 5000

    ORDER BY total_gasto DESC
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 08
# SUBQUERY
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 08 — Quais clientes gastaram mais que a média?")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        c.nome AS cliente,
        SUM(i.quantidade * i.preco_unitario) AS total_gasto

    FROM clientes c

    JOIN pedidos p
        ON c.id_cliente = p.id_cliente

    JOIN itens_pedido i
        ON p.id_pedido = i.id_pedido

    GROUP BY c.nome

    HAVING total_gasto > (
        SELECT AVG(total_gasto)

        FROM (
            SELECT
                c.nome,
                SUM(i.quantidade * i.preco_unitario) AS total_gasto

            FROM clientes c

            JOIN pedidos p
                ON c.id_cliente = p.id_cliente

            JOIN itens_pedido i
                ON p.id_pedido = i.id_pedido

            GROUP BY c.nome
        ) AS gastos
    )

    ORDER BY total_gasto DESC
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 09
# CASE WHEN
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 09 — Classificar os produtos de acordo com o preço")
print(">= 2000 → Caro | >= 1000 → Médio | < 1000 → Barato")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        p.nome,
        p.preco,

        CASE
            WHEN p.preco >= 2000 THEN 'Caro'
            WHEN p.preco >= 1000 THEN 'Médio'
            ELSE 'Barato'
        END AS classificacao

    FROM produtos p
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 10
# COUNT()
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 10 — Quantos pedidos cada cliente realizou?")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        c.nome,
        COUNT(p.id_pedido) AS quantidade_pedidos

    FROM clientes c

    JOIN pedidos p
        ON p.id_cliente = c.id_cliente

    GROUP BY c.nome
""", conexao)

print(df)


# ============================================================
# EXERCÍCIO 11
# MAX() + MIN()
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 11 — Qual é o maior e o menor preço dos produtos?")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT 
        MAX(p.preco) AS maior_preco,
        MIN(p.preco) AS menor_preco
    FROM produtos p
""",conexao)

print(df)

# ============================================================
# EXERCÍCIO 12
# DISTINCT
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 12 — Quais cidades possuem clientes cadastrados?")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT DISTINCT
        c.cidade
    FROM clientes c
""",conexao)

print(df)


# ============================================================
# EXERCÍCIO 13
# IN + BETWEEN
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 13 — Buscar produtos dentro de uma faixa de preço")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
    p.nome,
    p.preco,
    p.id_categoria
    FROM produtos p
    WHERE p.preco BETWEEN 500 AND 2000 
    AND p.id_categoria IN (1,2,3)
""",conexao)

print(df)


# ============================================================
# EXERCÍCIO 14
# LIKE
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 14 — Buscar clientes pelo nome")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
    c.nome,
    c.email,
    c.cidade
    FROM clientes c
    WHERE c.nome LIKE 'A%'
""",conexao)

print(df)


# ============================================================
# EXERCÍCIO 15
# LEFT JOIN
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 15 — Encontrar clientes que não fizeram pedidos")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT 
    c.nome,
    p.id_pedido
    FROM clientes c
    LEFT JOIN pedidos p
        ON c.id_cliente = p.id_cliente
    WHERE p.id_pedido is NULL
""",conexao)

print(df)


# ============================================================
# EXERCÍCIO 16
# NULL + COALESCE
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 16 — Substituir valores NULL por 'Não informado'")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        c.nome,
        COALESCE(c.email, 'Não informado') AS email,
        c.cidade,
        c.estado

    FROM clientes c
""", conexao)

print(df)

# ============================================================
# EXERCÍCIO 17
# FUNÇÕES DE DATA
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 17 — Analisar pedidos por data")
print("=" * 60)

df = pd.read_sql_query("""
    SELECT
        strftime('%Y', p.data_pedido) AS ano,
        COUNT(p.id_pedido) AS quantidade_pedidos

    FROM pedidos p
    GROUP BY ano
    ORDER BY ano
""",conexao)

print(df)

# ============================================================
# EXERCÍCIO 18
# CTE — WITH
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 18 — Utilizar uma CTE para organizar uma consulta")
print("=" * 60)

df = pd.read_sql_query("""
    WITH gastos AS(
        SELECT
        c.nome,
            SUM(ip.preco_unitario * ip.quantidade) AS total_gasto
        FROM clientes c 
        JOIN pedidos p
            ON c.id_cliente = p.id_cliente
        JOIN itens_pedido ip
            ON p.id_pedido = ip.id_pedido
        GROUP BY c.nome) SELECT *
        FROM gastos 
        WHERE total_gasto >5000
""",conexao)

print(df)

# ============================================================
# EXERCÍCIO 19
# WINDOW FUNCTIONS
# ROW_NUMBER() / RANK()
# ============================================================

print("\n" + "=" * 60)
print("EXERCÍCIO 19 — Criar um ranking de clientes por faturamento")
print("=" * 60)

df = pd.read_sql_query("""
      SELECT
        c.nome,
            SUM(ip.preco_unitario * ip.quantidade) AS total_pedido,
             RANK() OVER(
                        ORDER BY SUM(ip.preco_unitario * ip.quantidade) DESC)
                        AS ranking
        FROM clientes c 
        JOIN pedidos p
            ON c.id_cliente = p.id_cliente
        JOIN itens_pedido ip
            ON p.id_pedido = ip.id_pedido
        GROUP BY p.id_pedido
       
""",conexao)

print(df)


# ============================================================
# ENCERRAMENTO
# ============================================================

conexao.close()