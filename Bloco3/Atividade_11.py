class Usuario:

    def __init__(self, nome, email):

        self.nome = nome
        self.email = email

    def acessoAdmin(self):

        return False

class Administrador(Usuario):

    def __init__(self, nome, email):

        super().__init__(nome, email)

    def acessoAdmin(self):

        return True

def painelAdmin(classe):

    if classe.acessoAdmin() == True:

        print("Painel Admin\n\n1- Cadastrar usuário\n2- Atualizar cadastro de um usuário\n3- Cancelar conta de um usuário")

    else:

        print("Você não possui o privilégio nescessário para acessar este painel")


usuario1 = Usuario("Carlos", "carlos@gmail.com")
admin1 = Administrador("José", "jose@gmail.com")

painelAdmin(admin1)
painelAdmin(usuario1)