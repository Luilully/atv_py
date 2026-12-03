class ContaBancaria:

    def __init__(self, titular, saldo):

        self.titular = titular
        self.saldo = saldo

class ContaPoupança(ContaBancaria):

    def __init__(self, titular, saldo, rendimento):

        super().__init__(titular,saldo)
        self.rendimento = rendimento

    def render(self):

        if self.rendimento > 0:

            self.saldo *= (1 + (self.rendimento/100))

            print(f"A conta rendeu {self.rendimento}% e aumento seu saldo da conta para: {self.saldo:.2f}")

conta1 = ContaPoupança("José", 10000, 10)

conta1.render()
conta1.render()
conta1.render()
conta1.render()