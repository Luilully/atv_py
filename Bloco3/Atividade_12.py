class Veiculo:

    def __init__(self, marca, ano):

        self.marca = marca
        self.ano = ano

    def descricao(self):

        print(f"\nMarca: {self.marca}\nAno: {self.ano}\n")

class Caminhao(Veiculo):

    def __init__(self, marca, ano, capacidade):

        super().__init__(marca, ano)
        self.capacidade = capacidade

    def descricao(self):

        print(f"\nMarca: {self.marca}\nAno: {self.ano}\nCapacidade: {self.capacidade} Toneladas\n")

carro1 = Veiculo("Honda", 2020)
carro2 = Caminhao("Scania", 2026, 3)

carro1.descricao()

carro2.descricao()