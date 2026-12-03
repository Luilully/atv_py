class Animal:

    def __init__(self, nome, idade):

        self.nome = nome
        self.idade = idade

    def som(self):

        print("Este animal emite um som genérico")

class Gato(Animal):

    def __init__(self, nome, idade, raca):

        super().__init__(nome, idade)
        self.raca = raca

    def som(self):

        print(f'O gato {self.nome} da raça {self.raca} está miando:\n\"Miau!\" - disse o gato')

gato1 = Gato("Garfield", 48, "Persa")
gato1.som()