import sqlite3

conexao = sqlite3.connect("dados.db")
cursor = conexao.cursor()

print("Conexão concluida!")


# Criar tabelas
def criar_banco():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes(
        id_cliente INTEGER PRIMARY KEY,
        nome TEXT,
        email TEXT,
        data_cadastro TEXT,
        cidade TEXT,
        estado TEXT)
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categorias(
        id_categoria INTEGER PRIMARY KEY,
        nome TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fornecedores(
        id_fornecedor INTEGER PRIMARY KEY,
        nome TEXT,
        cidade TEXT,
        estado TEXT)
    """)

    cursor.execute("""
        CREATE TABLE  IF NOT EXISTS produtos(
        id_produto INTEGER PRIMARY KEY,
        nome TEXT,
        preco REAL,
        estoque INTEGER,
        id_categoria INTEGER ,
        id_fornecedor INTEGER,
        FOREIGN KEY(id_categoria)
            REFERENCES categorias(id_categoria),
        FOREIGN KEY(id_fornecedor)
            REFERENCES fornecedores(id_fornecedor)
            )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos(
        id_pedido INTEGER PRIMARY KEY,
        id_cliente INTEGER,
        data_pedido TEXT,
        status TEXT CHECK(status IN ('Concluído', 'Não Concluído')),
        FOREIGN KEY(id_cliente)
            REFERENCES clientes(id_cliente))
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itens_pedido(
        id_item INTEGER PRIMARY KEY,
        id_pedido INTEGER,
        id_produto  INTEGER,
        quantidade INTEGER,
        preco_unitario REAL,
        FOREIGN KEY (id_pedido)
            REFERENCES pedidos(id_pedido),
        FOREIGN KEY (id_produto)
            REFERENCES produtos(id_produto))
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pagamentos(
        id_pagamento INTEGER PRIMARY KEY,
        id_pedido INTEGER,
        forma_pagamento TEXT CHECK(forma_pagamento IN ('Pix','Cartão','Boleto')),
        valor REAL,
        data_pagamento TEXT,
        status TEXT CHECK(status IN ('Pago','Pendente','Cancelado')),
        FOREIGN KEY (id_pedido)
            REFERENCES pedidos(id_pedido)
        )
    """)


conexao.commit()