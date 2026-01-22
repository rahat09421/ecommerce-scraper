import requests
from bs4 import BeautifulSoup
import csv

url = "http://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:
    print("Success! Connected. Fetching books...\n")
    
    soup = BeautifulSoup(response.content, "html.parser")
    
    all_books = soup.find_all("article", class_="product_pod")
    
    with open("books.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Book Title", "Price (£)"])
        
        for book in all_books:
            title_element = book.h3.find("a")
            book_title = title_element["title"]
            book_price = book.find("p", class_="price_color").text
            clean_price = book_price[1:] # Remove the £ sign
            
            writer.writerow([book_title, clean_price])
            print(f"Saved: {book_title}")
    print("\nDone! Data saved to 'books.csv'")
    
else:
    print(f"Failed to connect.")