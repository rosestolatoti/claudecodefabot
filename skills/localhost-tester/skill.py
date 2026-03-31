from playwright.sync_api import sync_playwright
import requests
import os

def testar_localhost(url: str, screenshot_path: str = 'screenshot_local.png') -> dict:
    """
    Abre a URL local, tira screenshot, retorna status do site e caminhos salvos.
    """
    resp = None
    try:
        resp = requests.get(url, timeout=5)
        status = resp.status_code
    except Exception as e:
        status = f"Erro conexão: {e}"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.screenshot(path=screenshot_path, full_page=True)
        logs = []
        page.on("console", lambda msg: logs.append(msg.text))
        browser.close()
    return {"url": url, "status": status, "screenshot": screenshot_path, "console_logs": logs}

# Exemplo de uso:
# testar_localhost('http://localhost:3000')