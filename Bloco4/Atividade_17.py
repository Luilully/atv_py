class DocumentoPDF:


    def imprimir(texto):

        return f"\nPDF:\n{texto}\n"

class DocumentoWord:

    def imprimir(texto):

        return f"\nWord:\n{texto}\n"


def impressao(classe, texto):

    print(classe.imprimir(texto))

impressao(DocumentoPDF, "Texto do PDF")
impressao(DocumentoWord, "Texto do Docx")