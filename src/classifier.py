import csv
import math

class ProfileManager:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.profiles = {}

    def load_profiles(self) -> dict:
        """
        Lê o arquivo CSV de frequências e converte para um dicionário em memória.
        Formato de saída: {'Portuguese': {'a': 14.634, 'b': 1.043, ...}, 'English': {...}}
        """
        try:
            with open(self.filepath, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=';')
                
                # Identifica todos os idiomas presentes no cabeçalho e exclui a coluna 'Letter'
                idiomas = [coluna for coluna in reader.fieldnames if coluna != 'Letter']
                
                # Inicializa os dicionários para cada idioma
                for idioma in idiomas:
                    self.profiles[idioma] = {}
                    
                # Itera sobre as linhas convertendo os dados
                for row in reader:
                    letra = row['Letter'].lower()
                    
                    for idioma in idiomas:
                        valor_str = row[idioma].strip()
                        
                        # Limpeza aprimorada: remove '%' e '*'
                        valor_limpo = valor_str.replace('%', '').replace('*', '').strip()
                        
                        # Conversão para float (tratando '0' ou strings vazias após limpeza)
                        if valor_limpo == '0' or not valor_limpo:
                            valor_float = 0.0
                        else:
                            valor_float = float(valor_limpo)
                            
                        self.profiles[idioma][letra] = valor_float
                        
            return self.profiles
            
        except FileNotFoundError:
            raise FileNotFoundError(f"Arquivo não encontrado no caminho: {self.filepath}. Verifique o diretório 'data/'.")
        except Exception as e:
            raise RuntimeError(f"Erro ao processar o arquivo de perfis: {e}")

class LanguageClassifier:
    @staticmethod
    def calculate_euclidean_distance(freq_texto: dict, freq_idioma: dict) -> float:
        """
        Calcula a distância euclidiana entre dois dicionários de frequência.
        A fórmula soma o quadrado da diferença de cada letra e tira a raiz quadrada.
        """
        soma_quadrados = 0.0
        # O alfabeto funciona como as dimensões do nosso vetor
        alfabeto = 'abcdefghijklmnopqrstuvwxyz'
        
        for letra in alfabeto:
            # Pega o valor da letra no texto e no idioma (usa 0.0 caso não exista)
            val_texto = freq_texto.get(letra, 0.0)
            val_idioma = freq_idioma.get(letra, 0.0)
            
            # Subtrai e eleva ao quadrado
            soma_quadrados += (val_texto - val_idioma) ** 2
            
        return math.sqrt(soma_quadrados)

    @staticmethod
    def predict(freq_texto: dict, perfis_referencia: dict) -> tuple:
        """
        Compara as frequências do texto contra todos os perfis e retorna 
        o idioma com a menor distância (maior similaridade).
        Retorna: (idioma_detectado, valor_da_distancia)
        """
        if not freq_texto or not perfis_referencia:
            raise ValueError("Frequências do texto ou perfis de referência não podem estar vazios.")

        melhor_idioma = None
        # Inicializa com um valor infinito para que qualquer primeira distância seja menor
        menor_distancia = float('inf') 

        # Itera sobre o dicionário de perfis carregado pelo ProfileManager
        for idioma, freq_idioma in perfis_referencia.items():
            distancia = LanguageClassifier.calculate_euclidean_distance(freq_texto, freq_idioma)
            
            # Se encontrou uma distância menor, atualiza o vencedor
            if distancia < menor_distancia:
                menor_distancia = distancia
                melhor_idioma = idioma
                
        return melhor_idioma, menor_distancia

# Bloco de teste rápido integrado
if __name__ == "__main__":
    import os
    from text_processing import TextNormalizer, FrequencyAnalyzer 
    
    # 1. Carrega os perfis
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'letter_frequency.csv')
    manager = ProfileManager(csv_path)
    perfis = manager.load_profiles()
    
    # 2. Prepara um texto de teste
    texto_espanhol = "Hola, mi nombre es Leandro Mario. Me gusta mucho estudiar ingeniería de datos y programación."
    print(f"Texto de teste: '{texto_espanhol}'")
    
    # 3. Limpa e gera frequências
    texto_limpo = TextNormalizer.clean_text(texto_espanhol)
    freq_texto = FrequencyAnalyzer.calculate_relative_frequency(texto_limpo)
    
    # 4. Classifica
    idioma, score = LanguageClassifier.predict(freq_texto, perfis)
    
    print("\nResultado da Classificação:")
    print(f"Idioma detectado: {idioma}")
    print(f"Distância Euclidiana: {score:.2f} (quanto menor, mais próximo)")