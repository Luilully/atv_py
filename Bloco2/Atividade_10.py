class LivroBiblioteca:

    def __init__(self, titulo, autor, disponibilidade = True):

        self.titulo = titulo
        self.autor = autor
        self.disponibilidade = disponibilidade

    def emprestarLivro(self):

        if self.disponibilidade == True:

            self.disponibilidade = False

            print(f"\nLivro \"{self.titulo}\" emprestado")

        else:

            print("\nLivro já emprestado á outro leitor")

    def devolverLivro(self):

        if self.disponibilidade == False:

            self.disponibilidade = True

            print(f"\nLivro \"{self.titulo}\" devolvido")

        else:

            print("\nLivro já em posse da biblioteca")

livro1 = LivroBiblioteca("Viagem ao Centro da Terra", "Júlio Verne")

livro2 = LivroBiblioteca("A odisseia", "Homero")

livro1.emprestarLivro()
livro1.emprestarLivro()
livro1.devolverLivro()
livro1.devolverLivro()

livro2.emprestarLivro()
livro2.emprestarLivro()
livro2.devolverLivro()
livro2.devolverLivro()
