class Email:

    def __init__(self, remetente, destinatario, assunto):

        self.remetente = remetente
        self.destinatario = destinatario
        self.assunto = assunto

    def enviar(self):

        print(f"\nDe: {self.remetente}\nPara: {self.destinatario}\n{self.assunto}\n")

email1 = Email("Luiza@gmail.com", "Apolo@gmail.com", "Como você está?\n\nSegue em anexo os arquivos referentes ao projeto integrador\nMe retorne assim que finalizar a organização do projeto\n\nAtenciosamente,\nLuiza")
email2 = Email("Luiza@gmail.com", "Apolo@gmail.com", "Ok, estarei terminando o projeto assim que possível!\n\nAtenciosamente,\napolo")

email1.enviar()

email2.enviar()