

from scraper.scraper import fetch_news

from database.database import (
    save_news,
    get_all_news,
    create_database
)

from utils.filters import (
    filter_by_keyword,
    filter_by_source,
    filter_by_date
)

from export.csv_export import export_csv
from export.excel_export import export_excel
from export.json_export import export_json

from utils.logger import logger



def display_news(news_list):

    if not news_list:

        print("\nNo news found.\n")
        return


    #print("\n" + "=" * 90)


    for index, news in enumerate(news_list, start=1):

        print(f"\n{index}. {news['title']}")
        print(f"Source : {news['source']}")
        print(f"Date   : {news['date']}")
        print(f"URL    : {news['url']}")


    #print("=" * 90)



def main():


    # Create Database

    create_database()


    # Load existing news

    news_data = get_all_news()


    logger.info(
        "Application Started"
    )


    while True:


        print("""
                 ====News Aggregator CLI====

                    1. Fetch Latest News
                    2. Show All News
                    3. Filter By Keyword
                    4. Filter By Source
                    5. Filter By Date
                    6. Export CSV
                    7. Export Excel
                    8. Export JSON
                    9. Exit

                
            """)


        choice = input(
            "Enter your choice: "
        ).strip()



        
        # Fetch News

        if choice == "1":


            try:

                new_news = fetch_news()


                save_news(new_news)


                news_data = get_all_news()


                print(
                    f"\n{len(new_news)} articles fetched."
                )


            except Exception as error:

                logger.error(error)

                print(
                    "Error while fetching news."
                )



        # Show News

        elif choice == "2":


            news_data = get_all_news()

            display_news(news_data)



        
        # Keyword Filter
        

        elif choice == "3":


            keyword = input(
                "Enter keyword: "
            )


            result = filter_by_keyword(
                news_data,
                keyword
            )


            display_news(result)



        
        # Source Filter
        
        elif choice == "4":


            source = input(
                "Enter source: "
            )


            result = filter_by_source(
                news_data,
                source
            )


            display_news(result)



        
        # Date Filter
       
        elif choice == "5":


            date = input(
                "Enter date YYYY-MM-DD: "
            )


            result = filter_by_date(
                news_data,
                date
            )


            display_news(result)



        # CSV Export

        elif choice == "6":


            export_csv(news_data)

            print(
                "CSV Export Completed."
            )



        
        # Excel Export
        
        elif choice == "7":


            export_excel(news_data)

            print(
                "Excel Export Completed."
            )



        
        # JSON Export
        
        elif choice == "8":


            export_json(news_data)

            print(
                "JSON Export Completed."
            )



        elif choice == "9":


            logger.info(
                "Application Closed"
            )


            print(
                "\nThank you for using News Aggregator CLI."
            )

            break



        else:

            print(
                "\nInvalid choice."
            )



if __name__ == "__main__":

    main()