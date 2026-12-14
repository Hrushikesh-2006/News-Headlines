
import requests
from bs4 import BeautifulSoup

# News website URL
url = "https://www.bbc.com/news"

# Request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    # Fetch website HTML
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    # Parse HTML using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract all h2 headline tags
    headlines = soup.find_all("h2")

    news_titles = []

    for headline in headlines:
        title = headline.get_text(strip=True)

        # Avoid empty and duplicate headlines
        if title and title not in news_titles:
            news_titles.append(title)

    # Save headlines into a text file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for index, title in enumerate(news_titles, start=1):
            file.write(f"{index}. {title}\n")

    print("News headlines scraped successfully!")
    print("Total headlines:", len(news_titles))
    print("Headlines saved in headlines.txt")

except requests.RequestException as error:
    print("Error fetching website:", error)
