import requests
from bs4 import BeautifulSoup
import pandas as pd
headers={
    'User_Agent':"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept-Language":"en-US,en;q=0.9"
}
url="https://www.amazon.in/s?k=laptop"
r=requests.get(url,headers=headers)
soup=BeautifulSoup(r.text,"html.parser")
titles=[]
prices=[]
products=soup.select(".s-result-item")
for p in products:
 title=p.select_one("h2 span")
 price=p.select_one(".a-price-whole")
 if title and price:
      titles.append(title.text)
      prices.append(price.text)
 df=pd.DataFrame({
    "titles":titles,
    "prices":prices
 }

 )     
 df.to_csv("../data/raw_data.csv")