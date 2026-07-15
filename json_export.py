
import json

from config import JSON_FILE
from utils.logger import logger


def export_json(news_list):
    """
    Export news articles to a JSON file.

    Parameters:
        news_list (list): List of news dictionaries.
    """

    if not news_list:
        print("\nNo news available to export.")
        return

    try:

        with open(JSON_FILE, "w", encoding="utf-8") as file:

            json.dump(
                news_list,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info(f"News exported to JSON: {JSON_FILE}")

        print(f"\nJSON file created successfully.")
        print(f"Location: {JSON_FILE}")

    except Exception as error:

        logger.error(error)

        print("\nError while exporting JSON.")