


def remove_duplicates(news_list):
    
    unique_news = []
    seen = set()

    for article in news_list:

        key = (
            article["title"].strip().lower(),
            article["url"].strip().lower()
        )

        if key not in seen:
            seen.add(key)
            unique_news.append(article)

    return unique_news