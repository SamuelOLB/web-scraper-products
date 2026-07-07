from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter


def create_excel(products):
    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Produtos"

    headers = [
        "Título",
        "Preço",
        "Disponibilidade"
    ]

    sheet.append(headers)

    for cell in sheet[1]:
        cell.font = Font(bold=True)

    for product in products:
        sheet.append([
            product["Título"],
            product["Preço"],
            product["Disponibilidade"]
        ])

    for column in sheet.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except Exception:
                pass

        sheet.column_dimensions[column_letter].width = max_length + 3

    sheet.auto_filter.ref = sheet.dimensions

    sheet.freeze_panes = "A2"

    workbook.save(output_folder / "produtos.xlsx")