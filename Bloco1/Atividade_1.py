class Email:

    def enviar(remetente, destinatario, assunto):

        return f"De: {remetente}\nPara: {destinatario}\n{assunto}"

print(Email.enviar("luiza@gmail.com", "apolo@gmail.com", "Como você está?\n\nSegue em anexo os arquivos referentes ao projeto integrador\nMe retorne assim que finalizar a organização do projeto\n\nAtenciosamente,\nLuiza"))