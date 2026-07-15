

import sqlite3

from config import DATABASE_NAME
from utils.logger import logger


def create_database():
    

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            source TEXT NOT NULL,
            date TEXT,
            url TEXT UNIQUE
        )
    """)

    connection.commit()
    connection.close()


def save_news(news_list):
    
    create_database()

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    inserted = 0

    for article in news_list:

        try:

            cursor.execute(
                """
                INSERT OR IGNORE INTO news
                (title, source, date, url)
                VALUES (?, ?, ?, ?)
                """,
                (
                    article["title"],
                    article["source"],
                    article["date"],
                    article["url"]
                )
            )

            if cursor.rowcount > 0:
                inserted += 1

        except Exception as error:
            logger.error(error)

    connection.commit()
    connection.close()

    logger.info(f"{inserted} articles saved into database.")


def get_all_news():
    """
    Return all saved news articles.
    """

    create_database()

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT title, source, date, url
        FROM news
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    news = []

    for row in rows:

        news.append(
            {
                "title": row[0],
                "source": row[1],
                "date": row[2],
                "url": row[3]
            }
        )

    return news