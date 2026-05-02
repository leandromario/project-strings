import unicodedata
import re
from collections import Counter

class TextNormalizer:
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Normaliza o texto: converte para minúsculas, remove acentos e 
        filtra tudo que não for letra de 'a' a 'z'.
        """
        # 1. Converte para minúsculas
        text = text.lower()
        
        # 2. Remove acentos e caracteres especiais usando unicodedata
        text = unicodedata.normalize('NFD', text)
        text = text.encode('ascii', 'ignore').decode('utf-8')
        
        # 3. Remove números, pontuação e espaços (mantém apenas a-z)
        text = re.sub(r'[^a-z]', '', text)
        
        return text

class FrequencyAnalyzer:
    @staticmethod
    def calculate_relative_frequency(cleaned_text: str) -> dict:
        """
        Calcula o percentual de ocorrência de cada letra (a-z) no texto limpo.
        Retorna um dicionário no formato: {'a': 12.5, 'b': 1.2, ...}
        """
        if not cleaned_text:
            return {}

        total_chars = len(cleaned_text)
        counts = Counter(cleaned_text)
        
        frequencies = {}
        # Inicializa o dicionário com todas as letras de a-z
        alfabeto = 'abcdefghijklmnopqrstuvwxyz'
        
        for char in alfabeto:
            # Regra de três para achar o percentual
            percentual = (counts.get(char, 0) / total_chars) * 100
            frequencies[char] = percentual
            
        return frequencies

# Bloco de teste rápido
if __name__ == "__main__":
    texto_bruto = "Olá, Mundo! 123. A programação em Python é simples e fácil?"
    print(f"Texto original: {texto_bruto}")
    
    # Testando o Normalizer
    texto_limpo = TextNormalizer.clean_text(texto_bruto)
    print(f"Texto limpo: {texto_limpo}")
    
    # Testando o Analyzer
    frequencias = FrequencyAnalyzer.calculate_relative_frequency(texto_limpo)
    
    print("\nFrequência das letras (amostra das 5 maiores):")
    # Ordena o dicionário para exibir as letras mais frequentes
    frequencias_ordenadas = sorted(frequencias.items(), key=lambda item: item[1], reverse=True)
    for letra, freq in frequencias_ordenadas[:5]:
        print(f"'{letra}': {freq:.2f}%")