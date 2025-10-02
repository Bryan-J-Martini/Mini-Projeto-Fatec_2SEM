import requests
from bs4 import BeautifulSoup
import pandas as pd

#Avaliação de filmes

#url do site de avalição de filmes
url = 'https://www.imdb.com/pt/chart/top/'


#enganar o site como se fosse um usuário web mesmo
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}


#requisitar acesso ao http
response = requests.get(url, headers= headers)

html = response.text

soup = BeautifulSoup(html, "html.parser")


dados = []
filme = soup.find_all('li')

for item in filme:

    titulo_tag = item.find("h3", class_="ipc-title__text")
    metadados = item.find_all("span", class_="cli-title-metadata-item")
    nota_tag = item.find("span", class_="ipc-rating-star--rating")

    if titulo_tag and len(metadados) >= 1:
        titulo = titulo_tag.get_text()
        ano = metadados[0].get_text()
        nota = nota_tag.get_text() if nota_tag else "N/A"

        dados.append({
            "Título": titulo,
            "Ano": ano,
            "Nota": nota
        })

print(len(filme))  #quantos itens estão sendo encontrados: filme, ano e nota

with open("filmes_extraido.txt", "w", encoding="utf-8") as f:
    for filme in dados:
        f.write(f"{filme['Título']} ({filme['Ano']}) - Nota: {filme['Nota']}\n")


print("✅ Notícias extraídas com sucesso!")

#teste de pandas para fazer tabelas(não necessário)
df = pd.DataFrame(dados)

df.to_csv("top_filmes_imdb.csv", index=False)

