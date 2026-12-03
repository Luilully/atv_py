import random

class Smartphone:

    def __init__(self, marca, modelo, bateria):
        self.marca = marca
        self.modelo = modelo
        self.bateria = bateria

    def carregar(self):

        tempo_carga = 120 * ((100 - self.bateria)/100)

        return f"O celular estará carregado em {tempo_carga:.0f} minutos"

celular1 = Smartphone("Iphone", "15", random.randrange(0,100,1))

print(celular1.carregar())