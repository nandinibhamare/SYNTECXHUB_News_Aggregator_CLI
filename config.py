

import os


# Project Directories

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)


# Database
DATABASE_NAME = os.path.join(DATA_DIR, "news.db")


# Export Files

CSV_FILE = os.path.join(DATA_DIR, "news.csv")

EXCEL_FILE = os.path.join(DATA_DIR, "news.xlsx")

JSON_FILE = os.path.join(DATA_DIR, "news.json")


# Log File

LOG_FILE = os.path.join(LOG_DIR, "app.log")


# Request Configuration

REQUEST_TIMEOUT = 15

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/137.0 Safari/537.36"
    )
}


# News Sources

NEWS_SOURCES = [
    {
        "name": "BBC",
        "url": "https://feeds.bbci.co.uk/news/rss.xml"
    },
    {
        "name": "Reuters",
        "url": "https://feeds.reuters.com/reuters/topNews"
    },
    {
        "name": "CNN",
        "url": "http://rss.cnn.com/rss/edition.rss"
    }
]


# NewsAPI (Optional)
# Replace with your own API key.

NEWS_API_KEY = "YOUR_NEWSAPI_KEY"

NEWS_API_URL = (
    "https://newsapi.org/v2/top-headlines"
)