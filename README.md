# Mini Projeto IMDb 🎬

Este projeto realiza a raspagem dos filmes mais bem avaliados do IMDb utilizando Python, com as bibliotecas `requests`, `BeautifulSoup` e `pandas`.

## 🔍 Objetivo

Extrair informações como **título**, **ano de lançamento** e **nota** dos filmes listados na página [IMDb Top Filmes (versão em português)](https://www.imdb.com/pt/) e salvar os dados em arquivos `.csv` e `.txt`.

## 🛠 Tecnologias utilizadas

- Python 3
- requests
- BeautifulSoup
- pandas

## 📦 Funcionalidades

- Acessa a página de filmes do IMDb
- Simula um navegador com cabeçalho HTTP
- Extrai dados dos filmes (título, ano, nota)
- Salva os dados em:
  - Arquivo CSV: `top_filmes_imdb.csv`
  - Arquivo TXT: `filmes_extraido.txt`

## 🚀 Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/mini_projeto_imdb.git
   cd mini_projeto_imdb
