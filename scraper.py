

import feedparser

from config import (
    NEWS_SOURCES,
    HEADERS,
    REQUEST_TIMEOUT
)

from scraper.parser import parse_article
from scraper.robots_checker import is_scraping_allowed

from utils.logger import logger
from utils.deduplication import remove_duplicates
from utils.retry_handler import make_request


def fetch_news():
    

    all_news = []

    logger.info("Fetching latest news...")

    for source in NEWS_SOURCES:

        try:

            logger.info(f"Fetching news from {source['name']}")

            # Check robots.txt
            if not is_scraping_allowed(source["url"]):
                logger.warning(
                    f"Skipping {source['name']} "
                    "because scraping is not allowed."
                )
                continue

            # Test URL availability using retry handler
            response = make_request(
                url=source["url"],
                headers=HEADERS,
                timeout=REQUEST_TIMEOUT
            )

            if response is None:
                logger.error(
                    f"Unable to connect to {source['name']}"
                )
                continue

            # Parse RSS Feed
            feed = feedparser.parse(response.content)

            for article in feed.entries:

                news = parse_article(
                    article,
                    source["name"]
                )

                if news:
                    all_news.append(news)

        except Exception as error:

            logger.error(
                f"{source['name']} : {error}"
            )

    logger.info(
        f"Fetched {len(all_news)} articles."
    )

    all_news = remove_duplicates(all_news)

    logger.info(
        f"Remaining after deduplication : {len(all_news)}"
    )

    return all_news


if __name__ == "__main__":

    news = fetch_news()

    print("\nLatest News\n")

    if not news:
        print("No news found.")

    else:

        for index, article in enumerate(news[:10], start=1):

            print(f"{index}. {article['title']}")
            print(f"Source : {article['source']}")
            print(f"Date   : {article['date']}")
            print(f"URL    : {article['url']}")
            print("-" * 80)