

def filter_by_keyword(news_list, keyword):
    

    if not keyword:
        return news_list

    keyword = keyword.lower().strip()

    filtered_news = []

    for article in news_list:

        title = article["title"].lower()

        if keyword in title:
            filtered_news.append(article)

    return filtered_news


def filter_by_source(news_list, source):
    

    if not source:
        return news_list

    source = source.lower().strip()

    filtered_news = []

    for article in news_list:

        if article["source"].lower() == source:
            filtered_news.append(article)

    return filtered_news


def filter_by_date(news_list, date):
    
    if not date:
        return news_list

    date = date.strip()

    filtered_news = []

    for article in news_list:

        if article["date"] == date:
            filtered_news.append(article)

    return filtered_news