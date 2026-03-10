
class Produto:

    def __init__(self, nome, codigo, categoria, quantidade, preco, descricao, fornecedor):
        self.nome       = nome
        self.codigo     = codigo
        self.categoria  = categoria
        self.quantidade = quantidade
        self.preco      = preco
        self.descricao  = descricao
        self.fornecedor = fornecedor



#  CLASSE ESTOQUE
#  Guarda todos os produtos e as ações
class Estoque:

    def __init__(self):
        self.lista_produtos = []   # lista que guarda todos os objetos Produto
        self.estoque_minimo = 5    # abaixo disso, dispara alerta

    #  Cadastrar novo produto 
    def cadastrar(self, nome, codigo, categoria, quantidade, preco, descricao, fornecedor):

        # Verifica se o código já existe na lista
        for p in self.lista_produtos:
            if p.codigo == codigo:
                print(f"\n⚠️  Código '{codigo}' já cadastrado!")
                return

        # Cria o objeto Produto e adiciona na lista
        novo = Produto(nome, codigo, categoria, quantidade, preco, descricao, fornecedor)
        self.lista_produtos.append(novo)
        print(f"\n✅ '{nome}' cadastrado com sucesso!")

    # ── Encontrar produto pelo código 
    def encontrar(self, codigo):
        for p in self.lista_produtos:
            if p.codigo == codigo:
                return p
        print(f"\n❌ Produto com código '{codigo}' não encontrado.")
        return None

    # ── Adicionar quantidade ao estoque 

    def adicionar(self, codigo, quantidade):
        produto = self.encontrar(codigo)
        if produto:
            produto.quantidade += quantidade
            print(f"\n✅ Adicionado! '{produto.nome}' agora tem {produto.quantidade} unidades.")

    # ── Remover quantidade do estoque 
    def remover(self, codigo, quantidade):
        produto = self.encontrar(codigo)
        if produto:
            if quantidade > produto.quantidade:
                print(f"\n❌ Sem estoque suficiente! Disponível: {produto.quantidade} unidades.")
                return
            produto.quantidade -= quantidade
            print(f"\n✅ Removido! '{produto.nome}' agora tem {produto.quantidade} unidades.")
            self.alerta_estoque_baixo(produto)

    # ── Atualizar quantidade manualmente ────────────────
    def atualizar(self, codigo, nova_quantidade):
        produto = self.encontrar(codigo)
        if produto:
            produto.quantidade = nova_quantidade
            print(f"\n✅ Estoque de '{produto.nome}' atualizado para {nova_quantidade} unidades.")
            self.alerta_estoque_baixo(produto)

    # ── Alerta de estoque baixo ─────────────────────────
    def alerta_estoque_baixo(self, produto):
        if produto.quantidade <= self.estoque_minimo:
            print(f"   🔔 ALERTA: Estoque baixo! Restam {produto.quantidade} unidades de '{produto.nome}'.")

    # ── Listar todos os produtos ────────────────────────
    def listar_tudo(self):
        if len(self.lista_produtos) == 0:
            print("\n📦 Nenhum produto cadastrado ainda.")
            return

        print(f"\n{'='*50}")
        print(f"  {len(self.lista_produtos)} produto(s) cadastrado(s)")
        print(f"{'='*50}")

        for p in self.lista_produtos:
            print(f"\n  Nome      : {p.nome}")
            print(f"  Código    : {p.codigo}")
            print(f"  Categoria : {p.categoria}")
            print(f"  Quantidade: {p.quantidade} unidades")
            print(f"  Preço     : R$ {p.preco:.2f}")
            print(f"  Descrição : {p.descricao}")
            print(f"  Fornecedor: {p.fornecedor}")
            print(f"  {'-'*46}")

    # ── Listar apenas produtos com estoque baixo ────────
    def listar_estoque_baixo(self):
        encontrou = False

        for p in self.lista_produtos:
            if p.quantidade <= self.estoque_minimo:
                if not encontrou:
                    print(f"\n🔔 Produtos com estoque baixo (≤ {self.estoque_minimo} unidades):")
                    encontrou = True
                print(f"   - {p.nome}  |  Código: {p.codigo}  |  Qtd: {p.quantidade}")

        if not encontrou:
            print("\n✅ Nenhum produto com estoque baixo.")


# ─────────────────────────────────────────
#  MENU PRINCIPAL
# ─────────────────────────────────────────
def mostrar_menu():
    print("\n" + "="*50)
    print("       SISTEMA DE GESTÃO DE ESTOQUE")
    print("="*50)
    print("  1 - Cadastrar produto")
    print("  2 - Adicionar ao estoque")
    print("  3 - Remover do estoque")
    print("  4 - Atualizar estoque manualmente")
    print("  5 - Listar todos os produtos")
    print("  6 - Ver produtos com estoque baixo")
    print("  0 - Sair")
    print("="*50)


# ─────────────────────────────────────────
#  INÍCIO DO PROGRAMA
# ─────────────────────────────────────────
estoque = Estoque()

# Produtos de exemplo já cadastrados para a apresentação
estoque.cadastrar("Notebook Dell",  "EL001", "Eletrônicos", 10, 3499.90, "Notebook i5 8GB RAM",     "Dell Brasil")
estoque.cadastrar("Camiseta Básica","VS001", "Vestuário",   50,   49.90, "Camiseta 100% algodão",   "Moda Atacado")
estoque.cadastrar("Mouse Sem Fio",  "EL002", "Eletrônicos",  3,   89.90, "Mouse wireless 2.4GHz",   "Logitech")
estoque.cadastrar("Monitor",  "M001", "Eletrônicos",  3,   980.90, "MOnitor Sony 17.3",   "Sony")

# Loop principal — fica rodando até o usuário digitar 0
while True:

    mostrar_menu()
    opcao = input("  Digite a opção desejada: ")

    if opcao == "1":
        print("\n--- CADASTRAR PRODUTO ---")
        nome       = input("Nome       : ")
        codigo     = input("Código     : ")
        categoria  = input("Categoria  : ")
        quantidade = int(input("Quantidade : "))
        preco      = float(input("Preço R$   : "))
        descricao  = input("Descrição  : ")
        fornecedor = input("Fornecedor : ")
        estoque.cadastrar(nome, codigo, categoria, quantidade, preco, descricao, fornecedor)

    elif opcao == "2":
        print("\n--- ADICIONAR AO ESTOQUE ---")
        codigo     = input("Código do produto        : ")
        quantidade = int(input("Quantidade a adicionar   : "))
        estoque.adicionar(codigo, quantidade)

    elif opcao == "3":
        print("\n--- REMOVER DO ESTOQUE ---")
        codigo     = input("Código do produto       : ")
        quantidade = int(input("Quantidade a remover    : "))
        estoque.remover(codigo, quantidade)

    elif opcao == "4":
        print("\n--- ATUALIZAR ESTOQUE ---")
        codigo          = input("Código do produto   : ")
        nova_quantidade = int(input("Nova quantidade     : "))
        estoque.atualizar(codigo, nova_quantidade)

    elif opcao == "5":
        estoque.listar_tudo()

    elif opcao == "6":
        estoque.listar_estoque_baixo()

    elif opcao == "0":
        print("\n👋 Sistema encerrado. Até logo!")
        break

    else:
        print("\n⚠️  Opção inválida! Digite um número do menu.")