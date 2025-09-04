# scrape_title.py
import requests
from bs4 import BeautifulSoup

print("🌐 Webpage Title Scraper")

# Ask user for a webpage URL
url = input("Enter a webpage URL (e.g., https://www.python.org): ").strip()

try:
    # Fetch the webpage
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # raise error if bad response

    # Parse the HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract the title
    title = soup.title.string.strip() if soup.title else "No title found"

    # Save to file
    with open("page_title.txt", "w", encoding="utf-8") as f:
        f.write(f"URL: {url}\n")
        f.write(f"Title: {title}\n")

    print(f"✅ Title extracted and saved to 'page_title.txt'")
    print(f"📄 Title: {title}")

except requests.exceptions.RequestException as e:
    print(f"❌ Error fetching page: {e}")
