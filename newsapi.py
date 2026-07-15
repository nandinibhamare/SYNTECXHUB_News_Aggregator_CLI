

import requests

from config import (
    NEWS_API_KEY,
    NEWS_API_URL,
    REQUEST_TIMEOUT
)
from utils.logger import logger


def fetch_news_api(country="us", category=None):
    

    if NEWS_API_KEY == "YOUR_NEWSAPI_KEY":

        logger.warning("NewsAPI Key not configured.")

        return []

    params = {
        "apiKey": NEWS_API_KEY,
        "country": country
    }

    if category:
        params["category"] = category

    try:

        response = requests.get(
            NEWS_API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        news_list = []

        for article in data.get("articles", []):

            news = {
                "title": article.get("title", "No Title"),
                "source": article.get("source", {}).get("name", "Unknown"),
                "date": article.get("publishedAt", "")[:10],
                "url": article.get("url", "")
            }

            news_list.append(news)

        logger.info(
            f"{len(news_list)} articles fetched from NewsAPI."
        )

        return news_list

    except Exception as error:

        logger.error(error)

        return []