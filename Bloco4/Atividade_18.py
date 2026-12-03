class FreteSedex:

    def calcularFrete(peso):

        return peso * 0.1

class FreteTransportadora:

     def calcularFrete(peso):

         return peso *0.15

print(FreteSedex.calcularFrete(10))
print(FreteTransportadora.calcularFrete(10))