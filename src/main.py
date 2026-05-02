import os
from scraper import WebScraper
from text_processing import TextNormalizer, FrequencyAnalyzer
from classifier import ProfileManager, LanguageClassifier

def main():
    print("==================================================")
    print(" Identificador de Idioma por Frequência de Letras")
    print("==================================================")

    # 1. Carrega os perfis de conhecimento
    print("[1/4] Carregando perfis de referência...")
    caminho_csv = os.path.join(os.path.dirname(__file__), '..', 'data', 'letter_frequency.csv')
    
    try:
        manager = ProfileManager(caminho_csv)
        perfis_referencia = manager.load_profiles()
    except Exception as e:
        print(f"Erro fatal: {e}")
        return

    # 2. Solicita a URL ao usuário
    url = input("\n[2/4] Insira a URL da página para análise:\n> ").strip()
    if not url:
        print("URL não pode ser vazia. Encerrando.")
        return

    # 3. Faz o download e extrai o texto
    print("[3/4] Extraindo texto da página web...")
    try:
        texto_bruto = WebScraper.fetch_content(url)
        tamanho_original = len(texto_bruto)
        print(f"      - Obtidos {tamanho_original} caracteres.")
    except Exception as e:
        print(f"Erro na extração: {e}")
        return

    # 4. Processa o texto e classifica
    print("[4/4] Processando e calculando similaridade...")
    texto_limpo = TextNormalizer.clean_text(texto_bruto)
    tamanho_limpo = len(texto_limpo)
    
    if tamanho_limpo < 50:
         print("      [!] Aviso: O texto extraído é muito curto. A classificação pode ser imprecisa.")
    
    freq_texto = FrequencyAnalyzer.calculate_relative_frequency(texto_limpo)
    
    idioma, distancia = LanguageClassifier.predict(freq_texto, perfis_referencia)

    print("\n==================================================")
    print(" RESULTADO DA ANÁLISE")
    print("==================================================")
    print(f"O texto está em '{idioma}' com distância euclidiana de {distancia:.2f}")
    print("==================================================")

if __name__ == "__main__":
    main()