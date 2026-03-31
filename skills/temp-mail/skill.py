import requests

def gerar_email_temp() -> str:
    req = requests.get('https://www.1secmail.com/api/v1/?action=genRandomMailbox&count=1')
    req.raise_for_status()
    return req.json()[0]

def get_inbox(email: str) -> list:
    login, domain = email.split('@')
    r = requests.get(f'https://www.1secmail.com/api/v1/?action=getMessages&login={login}&domain={domain}')
    return r.json()

def read_mail(email: str, msgid: int) -> dict:
    login, domain = email.split('@')
    r = requests.get(f'https://www.1secmail.com/api/v1/?action=readMessage&login={login}&domain={domain}&id={msgid}')
    return r.json()

# Exemplo de uso:
# email = gerar_email_temp()
# inbox = get_inbox(email)
# if inbox:
#     msgid = inbox[0]['id']
#     conteudo = read_mail(email, msgid)