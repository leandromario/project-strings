# Project Strings

Projeto em Python para identificar o idioma de uma página web usando análise de frequência de letras.

O programa recebe uma URL, extrai o texto visível da página, normaliza o conteúdo e compara a frequência das letras com perfis de referência armazenados em CSV.

## Tecnologias

- Python 3.11+
- Poetry
- Requests
- BeautifulSoup

## Instalação

Instale as dependências com Poetry:

```bash
poetry install
```

## Como executar

Rode o programa principal:

```bash
poetry run python src/main.py
```

Depois, informe uma URL quando o terminal solicitar:

```text
[2/4] Insira a URL da página para análise:
> https://pt.wikipedia.org/wiki/Zico
```

## URLs de teste

Use estas páginas como referência para testar a classificação:

- https://pt.wikipedia.org/wiki/Zico
- https://en.wikipedia.org/wiki/Zico_(footballer)
- https://fr.wikipedia.org/wiki/Michel_Platini

## Estrutura básica

- `src/main.py`: ponto de entrada da aplicação.
- `src/scraper.py`: faz o download da página e extrai o texto.
- `src/text_processing.py`: limpa o texto e calcula frequências relativas.
- `src/classifier.py`: carrega os perfis de idioma e calcula a similaridade.
- `data/letter_frequency.csv`: base de frequência de letras por idioma.


