from core.browser import download_power655
from bs4 import BeautifulSoup


html = download_power655()

soup = BeautifulSoup(html, "html.parser")

rows = soup.select("tbody tr")

print("Rows:", len(rows))

for row in rows[:5]:
    cols = row.find_all("td")

    if len(cols) >= 3:
        print(cols[0].get_text(strip=True))
        print(cols[1].get_text(strip=True))
        print(cols[2].get_text(" ", strip=True))
        print("-" * 40)