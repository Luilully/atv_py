class LivroBiblioteca:

    def __init__(self, titulo, autor, disponibilidade = True):

        self.titulo = titulo
        self.autor = autor
        self.disponibilidade = disponibilidade

    def emprestarLivro(self):

        if self.disponibilidade == True:

            self.disponibilidade = False

            print(f"Livro {self.titulo} emprestado")

        else:

            print("Livro já emprestado á outro leitor")

    def devolverLivro(self):

        if self.disponibilidade == False:

            self.disponibilidade = True

            print(f"Livro {self.titulo} devolvido")

        else:

            print("Livro já em posse da biblioteca")

livro1 = LivroBiblioteca("Titulo do livro 1", "Autor do livro 1")

livro1.emprestarLivro()
livro1.emprestarLivro()
livro1.devolverLivro()
livro1.devolverLivro()