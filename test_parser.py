from scraper.parser import parse_article


sample = {
    "title": "Python 3.15 Released",
    "link": "https://example.com/python",
    "published_parsed": None
}

news = parse_article(sample, "Demo Source")

print(news)