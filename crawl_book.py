from pymongo import MongoClient
import requests
from bs4 import BeautifulSoup as bs

def scrape_and_push_to_mongo():
    lst_res = []

    # Cào dữ liệu từ nhiều trang
    for i in range(1, 5):
        url = f"https://books.toscrape.com/catalogue/page-{i}.html"

        try:
            r = requests.get(url)
            r.raise_for_status()

            html = r.content
            soup = bs(html, "html.parser")
            ol = soup.find('ol')
            li_list = ol.find_all('li')

            for li in li_list:
                title = li.h3.a['title']
                price = li.find(class_='price_color').text
                star = li.find(class_='star-rating')['class'][1]
                lst_res.append({"title": title, "price": price, "star": star})

        except requests.exceptions.RequestException as e:
            print(f"Error occurred: {e}")

    if lst_res:
        # Kết nối tới MongoDB container
        mongo_uri = "mongodb://mongodb:27017"
        client = MongoClient(mongo_uri)
        db = client['data_books']
        collection = db['books']

        collection.insert_many(lst_res)
        print("Data pushed to MongoDB container successfully.")
    else:
        print("No data to push.")
