import requests
from bs4 import BeautifulSoup

class WebScraper:
    @staticmethod
    def fetch_content(url: str) -> str:
        """
        Faz o download do conteúdo da URL e extrai apenas o texto visível.
        """
        try:
            # Adiciona um User-Agent para evitar bloqueios por parte do servidor
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            # Timeout curto para não travar a aplicação
            resposta = requests.get(url, headers=headers, timeout=10)
            resposta.raise_for_status()

            # Se o conteúdo não for texto/html, levanta erro (ex: PDFs ou Imagens)
            content_type = resposta.headers.get('Content-Type', '')
            if 'text' not in content_type:
                 raise ValueError("A URL não aponta para um conteúdo textual válido.")

            # Usa o BeautifulSoup para limpar as tags HTML de forma robusta
            soup = BeautifulSoup(resposta.text, 'html.parser')
            
            # Remove scripts, estilos e outros elementos não textuais
            for script in soup(["script", "style", "header", "footer", "nav"]):
                script.extract()
                
            texto_visivel = soup.get_text(separator=' ', strip=True)
            return texto_visivel

        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Falha de conexão com a URL: {e}")