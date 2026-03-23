import pandas as pd
import re
df=pd.read_csv("../data/raw_data.csv")
df.rename(columns={'titles':'title','prices':'price'},inplace=True)

df['price']=df['price'].str.replace(",","").astype(int)
def extract_ram(title):
     ram = re.search(r'(\d+)\s*GB', title, re.IGNORECASE)
     return int(ram.group(1)) if ram else None
def extract_storage(title):
     storage = re.search(r'(\d+)\s*GB\s*(SSD|M\.2|Emmc)', title, re.IGNORECASE)
     return int(storage.group(1)) if storage else None

def extract_processor(title):
     title = title.lower()
     if "i3" in title:
           return "i3"
     elif "i5" in title:
        return "i5"
     elif "i7" in title:
        return "i7"
     elif "ryzen 3" in title:
        return "Ryzen 3"
     elif "ryzen 5" in title:
        return "Ryzen 5"
     elif "ryzen 7" in title:
        return "Ryzen 7"
     else:
        return "other"
df['ram']=df['title'].apply(extract_ram)
df['storage']=df['title'].apply(extract_storage)
df['processor']=df['title'].apply(extract_processor) 
df=df.dropna()
df.to_csv("../data/clean_data.csv")
print("data cleaned saved successfully")

