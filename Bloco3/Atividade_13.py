class EletroDomestico:

    def __init__(self, voltagem, preco):

        self.voltagem = voltagem
        self.preco = preco

class Microondas(EletroDomestico):

    def __init__(self, voltagem, preco, potencia):

        super().__init__(voltagem,preco)
        self.potencia = potencia

    def funcionamento(self):

        print(f"O microondas está funcionando a {self.potencia} watts")

microondas1 = Microondas(110, 1000, 620)

microondas1.funcionamento()