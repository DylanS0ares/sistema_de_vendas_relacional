import sqlite3
import random
from datetime import datetime, timedelta
from faker import Faker


# ============================================================
# CONFIGURAÇÕES
# ============================================================

BANCO = "dados.db"

fake = Faker("pt_BR")

random.seed(42)
Faker.seed(42)


# Quantidade de registros que serão gerados
QTD_CATEGORIAS = 10
QTD_FORNECEDORES = 50
QTD_CLIENTES = 1000
QTD_PRODUTOS = 300
QTD_PEDIDOS = 2000


# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================

def data_aleatoria(inicio="2025-01-01", fim="2026-08-25"):
    """
    Gera uma data aleatória entre duas datas.
    """

    inicio = datetime.strptime(inicio, "%Y-%m-%d")
    fim = datetime.strptime(fim, "%Y-%m-%d")

    diferenca = fim - inicio

    dias = random.randint(0, diferenca.days)

    data = inicio + timedelta(days=dias)

    return data.strftime("%Y-%m-%d")


# ============================================================
# CONEXÃO
# ============================================================

conexao = sqlite3.connect(BANCO)
cursor = conexao.cursor()

print("Conectado ao banco de dados!")


# ============================================================
# LIMPAR DADOS ANTIGOS
# ============================================================

print("Limpando dados antigos...")

# A ordem é importante por causa das Foreign Keys.

cursor.execute("DELETE FROM pagamentos")
cursor.execute("DELETE FROM itens_pedido")
cursor.execute("DELETE FROM pedidos")
cursor.execute("DELETE FROM produtos")
cursor.execute("DELETE FROM clientes")
cursor.execute("DELETE FROM fornecedores")
cursor.execute("DELETE FROM categorias")


# ============================================================
# CATEGORIAS
# ============================================================

print("Gerando categorias...")

categorias = [
    ("Eletrônicos",),
    ("Informática",),
    ("Celulares",),
    ("Eletrodomésticos",),
    ("Casa",),
    ("Esportes",),
    ("Vestuário",),
    ("Móveis",),
    ("Acessórios",),
    ("Games",)
]

cursor.executemany("""
    INSERT INTO categorias (nome)
    VALUES (?)
""", categorias)


# ============================================================
# FORNECEDORES
# ============================================================

print("Gerando fornecedores...")

fornecedores = []

for _ in range(QTD_FORNECEDORES):

    fornecedores.append((
        fake.company(),
        fake.city(),
        fake.estado_sigla()
    ))


cursor.executemany("""
    INSERT INTO fornecedores
    (nome, cidade, estado)
    VALUES (?, ?, ?)
""", fornecedores)


# ============================================================
# CLIENTES
# ============================================================

print("Gerando clientes...")

clientes = []

for _ in range(QTD_CLIENTES):

    clientes.append((
        fake.name(),
        fake.unique.email(),
        data_aleatoria(),
        fake.city(),
        fake.estado_sigla()
    ))


cursor.executemany("""
    INSERT INTO clientes
    (nome, email, data_cadastro, cidade, estado)
    VALUES (?, ?, ?, ?, ?)
""", clientes)


# ============================================================
# PRODUTOS
# ============================================================

print("Gerando produtos...")

nomes_produtos = [
    "Notebook",
    "Mouse",
    "Teclado",
    "Monitor",
    "Headset",
    "Smartphone",
    "Tablet",
    "Smartwatch",
    "Televisão",
    "Geladeira",
    "Micro-ondas",
    "Liquidificador",
    "Cafeteira",
    "Air Fryer",
    "Sofá",
    "Mesa",
    "Cadeira",
    "Guarda-roupa",
    "Camiseta",
    "Calça",
    "Tênis",
    "Mochila",
    "Bicicleta",
    "Bola",
    "Controle",
    "Console",
    "Placa de vídeo",
    "SSD",
    "Memória RAM",
    "Fonte de alimentação"
]

produtos = []

for _ in range(QTD_PRODUTOS):

    nome_base = random.choice(nomes_produtos)

    nome = f"{nome_base} {fake.word().capitalize()}"

    preco = round(random.uniform(30, 5000), 2)

    estoque = random.randint(0, 300)

    id_categoria = random.randint(1, QTD_CATEGORIAS)

    id_fornecedor = random.randint(1, QTD_FORNECEDORES)

    produtos.append((
        nome,
        preco,
        estoque,
        id_categoria,
        id_fornecedor
    ))


cursor.executemany("""
    INSERT INTO produtos
    (nome, preco, estoque, id_categoria, id_fornecedor)
    VALUES (?, ?, ?, ?, ?)
""", produtos)


# ============================================================
# PEDIDOS + ITENS + PAGAMENTOS
# ============================================================

print("Gerando pedidos...")

pedidos = []
itens_pedido = []
pagamentos = []

id_item = 1

formas_pagamento = [
    "Pix",
    "Cartão",
    "Boleto"
]

status_pedido = [
    "Concluído",
    "Não Concluído"
]

status_pagamento = [
    "Pago",
    "Pendente",
    "Cancelado"
]


for id_pedido in range(1, QTD_PEDIDOS + 1):

    # --------------------------------------------------------
    # PEDIDO
    # --------------------------------------------------------

    id_cliente = random.randint(1, QTD_CLIENTES)

    data_pedido = data_aleatoria()

    status = random.choice(status_pedido)

    pedidos.append((
        id_cliente,
        data_pedido,
        status
    ))


    # --------------------------------------------------------
    # ITENS DO PEDIDO
    # --------------------------------------------------------

    # Cada pedido terá entre 1 e 5 produtos diferentes.

    quantidade_produtos = random.randint(1, 5)

    produtos_do_pedido = random.sample(
        range(1, QTD_PRODUTOS + 1),
        quantidade_produtos
    )

    valor_total = 0

    for id_produto in produtos_do_pedido:

        quantidade = random.randint(1, 5)

        # Buscar preço do produto.
        # produtos começa no ID 1.
        preco_unitario = produtos[id_produto - 1][1]

        valor_item = quantidade * preco_unitario

        valor_total += valor_item

        itens_pedido.append((
            id_item,
            id_pedido,
            id_produto,
            quantidade,
            preco_unitario
        ))

        id_item += 1


    # --------------------------------------------------------
    # PAGAMENTO
    # --------------------------------------------------------

    forma_pagamento = random.choice(formas_pagamento)

    # Se o pedido foi concluído, normalmente o pagamento será pago.
    if status == "Concluído":

        status_pagamento = "Pago"

    else:

        status_pagamento = random.choice([
            "Pendente",
            "Cancelado"
        ])


    pagamentos.append((
        id_pedido,
        forma_pagamento,
        round(valor_total, 2),
        data_pedido,
        status_pagamento
    ))


# ============================================================
# INSERIR PEDIDOS
# ============================================================

print("Inserindo pedidos...")

cursor.executemany("""
    INSERT INTO pedidos
    (id_cliente, data_pedido, status)
    VALUES (?, ?, ?)
""", pedidos)


# ============================================================
# INSERIR ITENS DOS PEDIDOS
# ============================================================

print("Inserindo itens dos pedidos...")

cursor.executemany("""
    INSERT INTO itens_pedido
    (id_item, id_pedido, id_produto, quantidade, preco_unitario)
    VALUES (?, ?, ?, ?, ?)
""", itens_pedido)


# ============================================================
# INSERIR PAGAMENTOS
# ============================================================

print("Inserindo pagamentos...")

cursor.executemany("""
    INSERT INTO pagamentos
    (id_pedido, forma_pagamento, valor, data_pagamento, status)
    VALUES (?, ?, ?, ?, ?)
""", pagamentos)


# ============================================================
# SALVAR
# ============================================================

conexao.commit()

print()
print("=" * 50)
print("BANCO POPULADO COM SUCESSO!")
print("=" * 50)

print(f"Categorias:    {len(categorias)}")
print(f"Fornecedores:  {len(fornecedores)}")
print(f"Clientes:      {len(clientes)}")
print(f"Produtos:      {len(produtos)}")
print(f"Pedidos:       {len(pedidos)}")
print(f"Itens:         {len(itens_pedido)}")
print(f"Pagamentos:    {len(pagamentos)}")

print("=" * 50)


# ============================================================
# FECHAR CONEXÃO
# ============================================================

conexao.close()

print("Conexão encerrada!")