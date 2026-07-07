from src.scraper import get_products
from src.excel import create_excel


def main():
    print("Coletando produtos...")

    products = get_products()

    print(f"{len(products)} produtos encontrados.")

    create_excel(products)

    print("Planilha criada com sucesso em output/produtos.xlsx")


if __name__ == "__main__":
    main()