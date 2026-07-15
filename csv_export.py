

import csv

from config import CSV_FILE
from utils.logger import logger


def export_csv(news_list):
    
    if not news_list:
        print("\nNo news available to export.")
        return

    try:

        with open(
            CSV_FILE,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            # Header Row
            writer.writerow([
                "Title",
                "Source",
                "Published Date",
                "URL"
            ])

            # Data Rows
            for article in news_list:

                writer.writerow([
                    article["title"],
                    article["source"],
                    article["date"],
                    article["url"]
                ])

        logger.info(f"News exported to CSV: {CSV_FILE}")

        print("\nCSV file created successfully.")
        print(f"Location : {CSV_FILE}")

    except Exception as error:

        logger.error(error)

        print("\nError while exporting CSV.")