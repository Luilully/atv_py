class Funcionario:

    def __init__(self, nome, cargo, salario):

        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def promover(self, novoCargo, novoSalario):

        self.cargo = novoCargo
        self.salario = novoSalario

    def mostrarFicha(self):

        print(f"\nNome: {self.nome}\nCargo: {self.cargo}\nSalario: R${self.salario}\n")


funcionario1 = Funcionario("Marcos", "Assistente", 2000)

funcionario1.mostrarFicha()

funcionario1.promover("CEO", 10000)

funcionario1.mostrarFicha()

funcionario2 = Funcionario("Luara", "CEO", 10000)

funcionario2.mostrarFicha()

funcionario2.promover("Assitente", 2000)

funcionario2.mostrarFicha()