class Cargo:

    def __init__(self, salario):

        self.salario = salario

    def calcular_bonus(self, bonus):

        return self.salario * bonus

class Desenvolvedor(Cargo):

    def __init__(self, salario):
        super().__init__(salario)
        self.bonus = 1.15

    def calcular_bonus(self):
        return super().calcular_bonus(self.bonus)


class Gerente(Cargo):

    def __init__(self, salario):
            super().__init__(salario)
            self.bonus = 1.35
    
    def calcular_bonus(self):
        return super().calcular_bonus(self.bonus)

desenvolvedor1 = Desenvolvedor(7000)
gerente1 = Gerente(7000)

print(f"{desenvolvedor1.calcular_bonus():.2f}")
print(f"{gerente1.calcular_bonus():.2f}")