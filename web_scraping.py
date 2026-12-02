import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text,"html.parser")

data = []

quotes = soup.find_all("div",class_="quote")

for quote in quotes:
    text = quote.find("span",class_="text").text
    author = quote.find("small",class_="author").text
    tags = quote.find_all("a",class_="tag")

    tag_names = [tag.text for tag in tags]

    data.append({
         "quote": text,
         "Author": author,
         "Tags": ", ".join(tag_names)
    })

df = pd.DataFrame(data)    

df.to_csv("quotes_dataset.csv",index=False)

print(df)

print("web scraping completed successfully!")