import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0"
}

query = "cafes in Delhi"
url = f"https://www.google.com/search?q={query.replace(' ', '+')}"

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "lxml")

results = []

for g in soup.find_all('div', class_='tF2Cxc'):
    title = g.find('h3')
    link = g.find('a')

    if title and link:
        results.append({
            "name": title.text,
            "link": link['href']
        })

df = pd.DataFrame(results)
df.to_csv("leads.csv", index=False)

print("Saved leads.csv")