class Funcionario:

    def __init__(self, nome, cargo, salario):

        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def promover(self, novoCargo, novoSalario):

        self.cargo = novoCargo
        self.salario = novoSalario

    def mostrarFicha(self):

        print(f"Nome: {self.nome}\nCargo: {self.cargo}\nSalario: R${self.salario}")

funcionario1 = Funcionario("Marcos", "Assistente", 2000)

funcionario1.mostrarFicha()

funcionario1.promover("CEO", 10000)

funcionario1.mostrarFicha()