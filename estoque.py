
# Sistema de Controle de Estoque

produtos = []

def cadastrar_produto(nome, quantidade):
    produto = {
        "nome": nome,
        "quantidade": quantidade
    }
    produtos.append(produto)
    print("Produto cadastrado com sucesso!")

def listar_produtos():
    print("\n--- ESTOQUE DE PRODUTOS ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
    else:
        for produto in produtos:
            print(
                f"Produto: {produto['nome']} | "
                f"Quantidade: {produto['quantidade']}"
            )

cadastrar_produto("Teclado", 10)
cadastrar_produto("Mouse", 15)
cadastrar_produto("Monitor", 5)

listar_produtos()
