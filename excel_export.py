

from openpyxl import Workbook
from openpyxl.styles import Font

from config import EXCEL_FILE
from utils.logger import logger


def export_excel(news_list):
    

    if not news_list:
        print("\nNo news available to export.")
        return

    try:

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "News"

        headers = [
            "Title",
            "Source",
            "Published Date",
            "URL"
        ]

        # Header Row
        for column, header in enumerate(headers, start=1):
            cell = sheet.cell(row=1, column=column)
            cell.value = header
            cell.font = Font(bold=True)

        # Data Rows
        row = 2

        for article in news_list:

            sheet.cell(row=row, column=1).value = article["title"]
            sheet.cell(row=row, column=2).value = article["source"]
            sheet.cell(row=row, column=3).value = article["date"]
            sheet.cell(row=row, column=4).value = article["url"]

            row += 1

        workbook.save(EXCEL_FILE)

        logger.info(f"News exported to Excel : {EXCEL_FILE}")

        print("\nExcel file created successfully.")
        print(f"Location : {EXCEL_FILE}")

    except Exception as error:

        logger.error(error)

        print("\nError while exporting Excel.")