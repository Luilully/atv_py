import random

class Smartphone:

    def __init__(self, marca, modelo, bateria):
        self.marca = marca
        self.modelo = modelo
        self.bateria = bateria

    def carregar(self):

        tempo_carga = 120 * ((100 - self.bateria)/100)

        return f"\nO {self.marca} {self.modelo} estará carregado em {tempo_carga:.0f} minutos"

celular1 = Smartphone("Samsung", "S23", random.randrange(0,100,1))
celular2 = Smartphone("Iphone", "17", random.randrange(0,100,1))

print(celular1.carregar())
print(celular2.carregar())