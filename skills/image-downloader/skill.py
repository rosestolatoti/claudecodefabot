import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from datetime import datetime

def baixar_imagens(url: str, save_root: str = "downloads") -> dict:
    """
    Baixa todas as imagens de uma página web para uma pasta organizada.
    """
    res = requests.get(url)
    res.raise_for_status()
    soup = BeautifulSoup(res.text, 'html.parser')
    domain = urlparse(url).netloc.replace('.', '_')
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    pasta = os.path.join(save_root, f"{domain}_{timestamp}")
    os.makedirs(pasta, exist_ok=True)
    imagens = set()
    for tag in soup.find_all(['img']):
        src = tag.get('src') or tag.get('data-src')
        if not src:
            continue
        img_url = urljoin(url, src)
        imagens.add(img_url)
    baixadas = []
    for i, img_url in enumerate(imagens):
        try:
            ext = os.path.splitext(urlparse(img_url).path)[-1] or ".jpg"
            nome_arquivo = f"img_{i:02}{ext}"
            caminho = os.path.join(pasta, nome_arquivo)
            resp = requests.get(img_url, timeout=10)
            resp.raise_for_status()
            with open(caminho, "wb") as f:
                f.write(resp.content)
            baixadas.append(caminho)
        except Exception as e:
            print(f"Falha ao baixar {img_url}: {e}")
    return {"total": len(baixadas), "arquivos": baixadas, "pasta": pasta}

# Exemplo de uso:
# baixar_imagens('https://exemplo.com/galeria')