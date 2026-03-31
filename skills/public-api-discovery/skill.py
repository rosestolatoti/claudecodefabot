import requests
from typing import List, Dict

def search_public_apis(query: str = "", category: str = "") -> List[Dict]:
    """
    Busca por APIs públicas gratuitas nos maiores diretórios disponíveis.
    Por padrão, busca no public-apis.io. Pode filtrar por query ou categoria.
    """
    url = "https://public-apis.io/api/search"
    params = {}
    if query:
        params['q'] = query
    if category:
        params['category'] = category
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    result = r.json()
    # Padrão: retorna lista de dicts com 'name', 'description', 'url', 'auth', 'category', etc.
    return result.get('results', [])

# Exemplo de uso:
if __name__ == "__main__":
    from pprint import pprint
    pprint(search_public_apis("football"))