

from datetime import datetime

from utils.logger import logger


def parse_article(article, source_name):
    
    try:

        title = article.get("title", "No Title").strip()

        url = article.get("link", "").strip()

        published_date = ""

        if hasattr(article, "published_parsed") and article.published_parsed:

            published_date = datetime(
                article.published_parsed.tm_year,
                article.published_parsed.tm_mon,
                article.published_parsed.tm_mday
            ).strftime("%Y-%m-%d")

        return {
            "title": title,
            "source": source_name,
            "date": published_date,
            "url": url
        }

    except Exception as error:

        logger.error(f"Parser Error : {error}")

        return None