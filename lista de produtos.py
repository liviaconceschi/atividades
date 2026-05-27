produtos = []

def adicionar_produto():
    nome = input("Digite o nome do produto: ")
    produtos.append(nome)
    print(f"Produto '{nome}' adicionado com sucesso!")


def listar_produtos():
    if not produtos:
        print("A lista de produtos está vazia.")
        return

    print("\n--- LISTA DE PRODUTOS ---")
    for i, nome in enumerate(produtos, start=1):
        print(f"{i}. {nome}")
    print("-------------------------")


def atualizar_produto():
    nome_antigo = input("Digite o nome do produto antigo: ")
    nome_novo = input("Digite o novo nome do produto: ")

    if nome_antigo in produtos:
        indice = produtos.index(nome_antigo)
        produtos[indice] = nome_novo
        print(f"Produto '{nome_antigo}' atualizado para '{nome_novo}'!")
    else:
        print(f"Erro: Produto '{nome_antigo}' não encontrado.")


def deletar_produto():
    nome = input("Digite o nome do produto que deseja deletar: ")

    if nome in produtos:
        produtos.remove(nome)
        print(f"Produto '{nome}' removido com sucesso!")
    else:
        print(f"Erro: Produto '{nome}' não encontrado.")


while True:

    print("\n=== MENU ===")
    print("1 - Adicionar produto")
    print("2 - Listar produtos")
    print("3 - Atualizar produto")
    print("4 - Deletar produto")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_produto()

    elif opcao == "2":
        listar_produtos()

    elif opcao == "3":
        atualizar_produto()

    elif opcao == "4":
        deletar_produto()

    elif opcao == "5":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")