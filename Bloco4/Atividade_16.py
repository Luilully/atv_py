class Notificacao:

    def enviar(remetente, destinatario, assunto):
    
            return f"\nDe: {remetente}\nPara: {destinatario}\n{assunto}"

class NotificacaoSMS(Notificacao):

    def enviar(remetente, destinatario, assunto):
         return f"\nChegou uma nova mensagem SMS para você: \n\nDe: {remetente}\nPara: {destinatario}\n{assunto}"

class NotificacaoEmail(Notificacao):

    def enviar( remetente, destinatario, assunto):
         return f"Chegou um Novo email de {remetente} para você: \n\nDe: {remetente}\nPara: {destinatario}\n{assunto}"

print(NotificacaoEmail.enviar(remetente="gabriel@gmail.com", destinatario="henrique@gmail.com", assunto="Olá, espero que esteja tudo bem com você\n\nSegue em anexo os arquivos referentes ao projeto integrador\nMe retorne assim que finalizar a organização do projeto\n\nAtenciosamente,\nGabriel"))

print(NotificacaoSMS.enviar(remetente="Gabriel",destinatario="Henrique",assunto="Te enviei um email lá com o restante do PI"))