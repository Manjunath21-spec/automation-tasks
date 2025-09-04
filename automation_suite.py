# automation_suite.py
import os
import shutil
import re
import requests
from bs4 import BeautifulSoup

# -------------------- MOVE JPG FILES --------------------
def move_jpgs():
    print("\n📂 Move .jpg files")
    source = input("Enter SOURCE folder path: ").strip()
    dest = input("Enter DESTINATION folder path: ").strip()

    try:
        os.makedirs(dest, exist_ok=True)
        moved = 0
        for file in os.listdir(source):
            if file.lower().endswith(".jpg"):
                shutil.move(os.path.join(source, file), os.path.join(dest, file))
                moved += 1
        print(f"✅ Moved {moved} .jpg file(s) from '{source}' to '{dest}'.")
    except FileNotFoundError:
        print("❌ Source folder not found.")

# -------------------- EXTRACT EMAILS --------------------
def extract_emails():
    print("\n📧 Email Extractor")
    input_file = input("Enter input text file name (e.g., sample.txt): ").strip()
    output_file = input("Enter output file name (e.g., emails.txt): ").strip()

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            text = f.read()

        email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        emails = re.findall(email_pattern, text)

        if emails:
            with open(output_file, "w", encoding="utf-8") as f:
                for email in emails:
                    f.write(email + "\n")
            print(f"✅ Found {len(emails)} email(s). Saved to '{output_file}'.")
        else:
            print("⚠️ No emails found in the file.")
    except FileNotFoundError:
        print("❌ File not found. Please check the filename and try again.")

# -------------------- SCRAPE WEBPAGE TITLE --------------------
def scrape_title():
    print("\n🌐 Webpage Title Scraper")
    url = input("Enter a webpage URL (e.g., https://www.python.org): ").strip()

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string.strip() if soup.title else "No title found"

        with open("page_title.txt", "w", encoding="utf-8") as f:
            f.write(f"URL: {url}\n")
            f.write(f"Title: {title}\n")

        print(f"✅ Title extracted and saved to 'page_title.txt'")
        print(f"📄 Title: {title}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching page: {e}")

# -------------------- MAIN MENU --------------------
def main():
    while True:
        print("\n🔹 Automation Suite - Choose an option:")
        print("1. Move .jpg files")
        print("2. Extract emails from text file")
        print("3. Scrape webpage title")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            move_jpgs()
        elif choice == "2":
            extract_emails()
        elif choice == "3":
            scrape_title()
        elif choice == "4":
            print("👋 Exiting Automation Suite. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
