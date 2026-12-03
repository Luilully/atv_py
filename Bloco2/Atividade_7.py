class Produto:

    def __init__(self, nome, valor, quantidade):

        self.nome = nome
        self.valor = valor
        self.quantidade = quantidade

    def alterarValor(self, novoValor):

        self.valor = novoValor

    def alterarQuantidade(self, novaQuantidade):

        self.quantidade = novaQuantidade

    def calcularValorEstoque(self):

        return f"O produto {self.nome} possui o valor em estoque de: R$ {(self.valor * self.quantidade)}"


produto1 = Produto("banana", 1, 2)

print(produto1.calcularValorEstoque())

produto1.alterarQuantidade(3)
produto1.alterarValor(4)

print(produto1.calcularValorEstoque())


print("\n")


produto2 = Produto("maça", 5, 6)

print(produto2.calcularValorEstoque())

produto2.alterarQuantidade(7)
produto2.alterarValor(8)

print(produto2.calcularValorEstoque())


print("\n")


produto3 = Produto("uva", 9, 10)

print(produto3.calcularValorEstoque())

produto3.alterarQuantidade(11)
produto3.alterarValor(12)

print(produto3.calcularValorEstoque())