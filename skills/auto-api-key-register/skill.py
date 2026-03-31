from playwright.sync_api import sync_playwright
import requests
import time

def gerar_email_temp():
    req = requests.get('https://www.1secmail.com/api/v1/?action=genRandomMailbox&count=1')
    req.raise_for_status()
    return req.json()[0]

def pegar_key_automatizada(url_registro: str, selectores: dict, painel_url: str, api_key_selector: str) -> str:
    """
    Faz o cadastro automático usando navegador headless, usando e-mail temp. Retorna a API key (ou status de falha).
    - url_registro: URL da página de registro
    - selectores: {campo_nome: CSS, campo_email: CSS, campo_senha: CSS, campo_submit: CSS}
    - painel_url: URL do painel pós-login
    - api_key_selector: CSS selector da API key no painel
    """
    email = gerar_email_temp()
    senha = "ApiSuperKey123!" # ou gere aleatoriamente

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url_registro)
        page.fill(selectores['nome'], "ApiUser")
        page.fill(selectores['email'], email)
        page.fill(selectores['senha'], senha)
        page.click(selectores['submit'])
        # Aguarda e confirma e-mail (extra - polling na API do 1secmail)
        time.sleep(5)
        login, domain = email.split('@')
        msgs = requests.get(f'https://www.1secmail.com/api/v1/?action=getMessages&login={login}&domain={domain}').json()
        ativacao_link = ""
        if msgs:
            msgid = msgs[0]['id']
            corpo = requests.get(f'https://www.1secmail.com/api/v1/?action=readMessage&login={login}&domain={domain}&id={msgid}').json()
            # Extrair ativação por link, considerando padrão comum:
            import re
            match = re.search(r'https?://\S+', corpo.get('body', ''))
            if match:
                ativacao_link = match.group(0)
        if ativacao_link:
            page.goto(ativacao_link)
            time.sleep(2)
        page.goto(painel_url)
        key = page.text_content(api_key_selector) or ''
        browser.close()
    return {'email_temp': email, 'api_key': key}

# Exemplo de uso:
# pegar_key_automatizada("https://newsapi.org/register", {"nome": "#name", "email": "#email","senha": "#password", "submit": "#register"}, "https://newsapi.org/account", "#api-key")