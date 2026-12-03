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

produto1 = Produto("banana", 1, 5)

print(produto1.calcularValorEstoque())

produto1.alterarQuantidade(10)
produto1.alterarValor(2)

print(produto1.calcularValorEstoque())