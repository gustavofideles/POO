class ItemPedido:
    def __init__(self, produto, quantidade, preco):
        self.__produto = produto 
        self.__quantidade = quantidade 
        self.__preco = preco

    @property
    def produto(self):
        return self.__produto
    
    def subtotal(self):
        return self.__quantidade * self.__preco 

class Pedido: 
    def __init__(self, cliente):
        self.__cliente = cliente 
        self.__itens = []


    def adicionar(self, item):
        self.__itens.append(item)

    def total(self):
        total = 0
        for i in self.__itens:
            total += i.subtotal()  
        return total 

    def __str__(self):
        linhas = [f"Cliente: {self.__cliente}"]
        for i in self.__itens:
            linhas.append(f"- {i.produto}: R$ {i.subtotal():.2f}")
        linhas.append(f"Total: R${self.total():.2f}")
        return "\n".join(linhas)

pedido = Pedido("Gustavo")
pedido.adicionar(ItemPedido("Caneta", 2, 3.50))
pedido.adicionar(ItemPedido("Caderno", 1, 20.00))
print(pedido)

      

    