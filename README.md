# Web Scraper - Quotes 

Scrapper que extrae frases célebres de quotes.toscrape.com y las exporta a CSV.

## Funcionalidades 

- Descarga HTML de la web automaticamente.
- Extrae frases y autores con BeautifulSoup
- Exporta datos a CSV (compatible con Excel)
- Control de errores (sin conexión, tiempo de respuesta y errores HTTP)

## Cómo ejecutar 

``` bash
# Instalar dependencias 
pip install requests beautifulsoup4

# Ejecutar 
pip scraper.py 
```

## Output esperado 
Conectando con https://quotes.toscrape.com...
Pagina descargada correctamente
Frases encontradas: 10

1.  Albert Einstein
    "The world as we have created it is a process of o...
    ...
    Datos guardados en 'frases.csv'
    Total filas: 10

## Archivos generados 

- `frases.csv` - datos extraidos (autor + texto)

## Tech Stack 

- Python 3.14
- requests
- BeautifulSoup4
- csv (built-in)

## Autor 

**Sergio González**
GitHub: [@sergiogongon05-eng](https://github.com/sergiogongon05-eng)

