class Instrumento:

    def som(self, barulho):

        print(barulho)

class Violao(Instrumento):

    def som(self):

        super().som("vão")

class Bateria(Instrumento):

    def som(self):

        super().som("ba-dum-tss")

v = Violao()
v.som()

b = Bateria()
b.som()