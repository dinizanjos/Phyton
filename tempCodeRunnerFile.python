# Lista de produtos
produtos = []

# Função para cadastrar um produto
def cadastrar_produto():
    print("\n📦 Cadastrar Produto")
    nome = input("Nome do produto: ")
    categoria = input("Categoria do produto: ")
    try:
        preco = float(input("Preço do produto (R$): "))
    except ValueError:
        print("❌ Preço inválido. Tente novamente.")
        return
    produto = {"nome": nome, "categoria": categoria, "preco": preco}
    produtos.append(produto)
    print("✅ Produto cadastrado com sucesso!\n")

# Função para listar categorias disponíveis
def listar_categorias():
    print("\n📂 Categorias disponíveis:")
    categorias = set(produto['categoria'] for produto in produtos)
    if categorias:
        for cat in categorias:
            print(f"- {cat}")
    else:
        print("Nenhuma categoria cadastrada ainda.")
    print()

# Função para listar produtos por categoria
def listar_por_categoria():
    categoria = input("Digite o nome da categoria: ")
    encontrados = [p for p in produtos if p['categoria'].lower() == categoria.lower()]
    
    if encontrados:
        print(f"\n📃 Produtos na categoria '{categoria}':")
        for p in encontrados:
            print(f"- {p['nome']} - R$ {p['preco']:.2f}")
    else:
        print("❌ Nenhum produto encontrado nessa categoria.\n")

# Função para realizar uma compra
def realizar_compra():
    print("\n🛍️ Iniciando compra...")
    carrinho = []
    total = 0.0
    while True:
        nome = input("Digite o nome do produto (ou 'fim' para terminar): ")
        if nome.lower() == 'fim':
            break
        produto = next((p for p in produtos if p['nome'].lower() == nome.lower()), None)
        if produto:
            carrinho.append(produto)
            total += produto['preco']
            print(f"✅ '{produto['nome']}' adicionado ao carrinho. Subtotal: R$ {total:.2f}")
        else:
            print("❌ Produto não encontrado.")

    if not carrinho:
        print("⚠️ Nenhum produto comprado.\n")
        return

    print(f"\n💰 Total sem desconto: R$ {total:.2f}")
    
    aplicar_desconto = input("Deseja aplicar um desconto? (s/n): ").lower()
    if aplicar_desconto == 's':
        tipo = input("Tipo de desconto - [1] Percentual ou [2] Valor fixo por produto? ")
        if tipo == '1':
            try:
                percentual = float(input("Digite o percentual de desconto (ex: 10 para 10%): "))
                total *= (1 - percentual / 100)
            except ValueError:
                print("❌ Valor inválido.")
        elif tipo == '2':
            try:
                desconto = float(input("Digite o valor de desconto por produto: "))
                total -= desconto * len(carrinho)
            except ValueError:
                print("❌ Valor inválido.")
        else:
            print("⚠️ Opção inválida. Nenhum desconto aplicado.")

    print(f"\n🧾 Total final da compra: R$ {total:.2f}\n")

# Menu principal
def menu():
    while True:
        print("\n========== GERENCIADOR DE MERCADO ==========")
        print("1️⃣  Cadastrar produto")
        print("2️⃣  Listar categorias")
        print("3️⃣  Listar produtos por categoria")
        print("4️⃣  Realizar compra")
        print("5️⃣  Sair")
        print("============================================")
        opcao = input("Digite a opção desejada: ")

        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            listar_categorias()
        elif opcao == '3':
            listar_por_categoria()
        elif opcao == '4':
            realizar_compra()
        elif opcao == '5':
            print("👋 Saindo... Até a próxima!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.\n")

# Iniciar o programa
menu()
