# 📰 News Aggregator CLI

A professional Python-based Command Line Application (CLI) that collects the latest news from multiple RSS sources, stores the data in an SQLite database, provides filtering options, and exports news to multiple file formats.


# 🚀 Features

* Fetch latest news from multiple RSS feeds
* Parse and clean news articles
* Remove duplicate news articles
* Store news in SQLite database
* Filter news by:

  * Keyword
  * Source
  * Date
* Export news to:

  * CSV
  * Excel
  * JSON
* Logging support
* Retry mechanism for failed requests
* Robots.txt compliance check
* Modular project structure

# 🛠 Technologies Used

* Python 3
* SQLite
* Feedparser
* Requests
* Pandas
* OpenPyXL
* Logging

---

#📁 Project Structure

```text
News_Aggregator_CLI/
│
├── app.py
├── config.py
├── data/
│   ├── news.db
│   ├── news.json
│   └── news.xlsx
├── database/
│   └── database.py
├── export/
│   ├── csv_export.py
│   ├── excel_export.py
│   └── json_export.py
├── scraper/
│   ├── scraper.py
│   ├── parser.py
│   ├── robots_checker.py
│   └── newsapi.py
├── utils/
│   ├── filters.py
│   ├── deduplication.py
│   ├── logger.py
│   └── retry_handler.py
└── logs/
    └── app.log
```

---

# 📋 Menu Options

1. Fetch Latest News
2. Show All News
3. Filter by Keyword
4. Filter by Source
5. Filter by Date
6. Export to CSV
7. Export to Excel
8. Export to JSON
9. Exit

---

# 📦 Export Formats

* CSV
* Excel (.xlsx)
* JSON
# 💾 Database

SQLite is used to store news articles locally.

Stored Fields:

* Title
* Source
* Date
* URL

Duplicate URLs are automatically ignored.

---

# 📌 Future Enhancements

* NewsAPI Integration
* Category Filtering
* Search by Author
* News Statistics Dashboard
* Email Notifications
* Streamlit Web Interface
