class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

    def __str__(self):
        return f'{self.nome} ({self.cpf})'

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f'{self.nome} - R$ {self.preco:.2f}'

class ItemCarrinho:
    def __init__(self, produto, quantidade=1):
        self.produto = produto
        self.quantidade = quantidade

    def subtotal(self):
        return self.produto.preco * self.quantidade

    def __str__(self):
        return f'{self.produto.nome} x{self.quantidade} -> R$ {self.subtotal():.2f}'

class CarrinhoDeCompras:
    def __init__(self, cliente):
        self.cliente = cliente
        self.itens = []

    def adicionar_produto(self, produto, quantidade=1):
        # adiciona novo item (não há edição/removal conforme pedido mínimo)
        for item in self.itens:
            if item.produto.nome.lower() == produto.nome.lower():
                item.quantidade += quantidade
                return
        self.itens.append(ItemCarrinho(produto, quantidade))

    def calcular_total(self):
        return sum(item.subtotal() for item in self.itens)

    def listar_itens(self):
        if not self.itens:
            return "Carrinho vazio."
        return '\n'.join(str(item) for item in self.itens)

    def __str__(self):
        return f'Carrinho de {self.cliente}:\n{self.listar_itens()}\nTotal: R$ {self.calcular_total():.2f}'

def ler_float(prompt):
    while True:
        try:
            return float(input(prompt).replace(',', '.'))
        except ValueError:
            print("Valor inválido. Tente novamente.")

def ler_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Valor inválido. Tente novamente.")

def main():
    print("=== Sistema de Compras (requisito mínimo) ===")
    nome = input("Digite o nome do cliente: ").strip()
    cpf = input("Digite o CPF do cliente: ").strip()
    cliente = Cliente(nome, cpf)

    carrinho = CarrinhoDeCompras(cliente)

    print("\nAdicione produtos ao carrinho. Deixe o nome vazio para finalizar.")
    while True:
        nome_prod = input("Nome do produto (enter para finalizar): ").strip()
        if nome_prod == "":
            break
        preco = ler_float("Preço do produto: R$ ")
        qtd = ler_int("Quantidade: ")
        if qtd <= 0:
            print("Quantidade deve ser >= 1. Produto não adicionado.")
            continue
        produto = Produto(nome_prod, preco)
        carrinho.adicionar_produto(produto, qtd)
        print("Produto adicionado.\n")

    print("\nResumo da compra:")
    print(carrinho)
    print("Obrigado. Programa encerrado.")

if __name__ == "__main__":
    main()