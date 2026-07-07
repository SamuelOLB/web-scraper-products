import requests
from bs4 import BeautifulSoup


URL = "https://books.toscrape.com/"


def get_products():
    response = requests.get(URL, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    books = soup.select("article.product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text.strip()
        availability = book.select_one(".availability").text.strip()

        products.append({
            "Título": title,
            "Preço": price,
            "Disponibilidade": availability
        })

    return products