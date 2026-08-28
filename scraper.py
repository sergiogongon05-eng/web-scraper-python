# Web Scraper: quotes.toscrape.com
# Autor: Sergio González 
# Fecha: Junio 2026

import requests
import csv
from bs4 import BeautifulSoup

# URL que voy a scrapear 

URL = "https://quotes.toscrape.com"

def descargar_pagina(url):
    """Descarga el HTML de una URL."""
    print(f"Conectando con {url}...")

    try:
        respuesta = requests.get(url, timeout=10) #Si la pagina no responde en 10 segundos --> error
        respuesta.raise_for_status()
        print("Pagina descargada correctamente")
        return respuesta.text

    except requests.exceptions.ConnectionError:
        print("Error: sin conexion a internet")
        return None
    except requests.exceptions.Timeout:
        print("Error: la web tardo demasiado")
    except requests.exceptions.HTTPError as e:
        print(f"Error HTTP: {e}")
        return None

    respuesta = requests.get(url)



def extraer_frases(html):
    """Extraemos frases y autores del HTML"""

    soup = BeautifulSoup(html, "html.parser") # analizador del HTML

    frases = soup.find_all("div", class_="quote") #Cogemos los div que es donde se encuentran las frases en la pagina

    resultados = []

    for frase in frases:
        texto = frase.find("span", class_="text").text
        autor = frase.find("small", class_="author").text

        resultados.append({
            "texto": texto,
            "autor": autor
        })

    return resultados 


def guardar_csv(datos, nombre_archivo='frases.csv'):
    """Guarda los datos extraídos en un archivo CSV."""

    with open(nombre_archivo, "w", newline="", encoding="utf-8") as archivo: # guardamos en frases csv 
        campos = ["autor", "texto"]
        writer = csv.DictWriter(archivo, fieldnames=campos)

        writer.writeheader()
        writer.writerows(datos)

    print(f"\n Datos guardados en '{nombre_archivo}'")
    print(f" Total filas: {len(datos)}")




 
html = descargar_pagina(URL)

if html:
    datos = extraer_frases(html)
    print(f"\n Frases encontradas: {len(datos)}\n") #imprime las frases totales que hay
    for i, item in enumerate(datos, 1): #Enumeramos y imprime autor y frase
        print(f"{i}. {item['autor']}")
        print(f"    {item['texto'][:50]}...")
        print()
    guardar_csv(datos)
