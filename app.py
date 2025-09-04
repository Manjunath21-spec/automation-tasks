# app.py
import os
import shutil
import re
import requests
from bs4 import BeautifulSoup
import streamlit as st

st.set_page_config(page_title="Automation Suite", page_icon="🤖", layout="centered")

st.title("🤖 Automation Suite")
st.write("A simple automation tool with three mini tasks:")

# -------------------- MOVE JPG FILES --------------------
def move_jpgs(source, dest):
    os.makedirs(dest, exist_ok=True)
    moved = 0
    for file in os.listdir(source):
        if file.lower().endswith(".jpg"):
            shutil.move(os.path.join(source, file), os.path.join(dest, file))
            moved += 1
    return moved

# -------------------- EXTRACT EMAILS --------------------
def extract_emails(text):
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(email_pattern, text)

# -------------------- SCRAPE WEBPAGE TITLE --------------------
def scrape_title(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    return soup.title.string.strip() if soup.title else "No title found"

# -------------------- STREAMLIT TABS --------------------
tab1, tab2, tab3 = st.tabs(["📂 Move JPGs", "📧 Extract Emails", "🌐 Scrape Title"])

with tab1:
    st.subheader("📂 Move JPG Files")
    source = st.text_input("Enter SOURCE folder path")
    dest = st.text_input("Enter DESTINATION folder path")
    if st.button("Move Files"):
        if os.path.exists(source):
            moved = move_jpgs(source, dest)
            st.success(f"✅ Moved {moved} .jpg file(s) to '{dest}'.")
        else:
            st.error("❌ Source folder not found.")

with tab2:
    st.subheader("📧 Extract Emails from Text")
    uploaded_file = st.file_uploader("Upload a text file", type=["txt"])
    if uploaded_file is not None:
        text = uploaded_file.read().decode("utf-8")
        emails = extract_emails(text)
        if emails:
            st.success(f"✅ Found {len(emails)} email(s).")
            st.text_area("Extracted Emails", "\n".join(emails), height=150)
        else:
            st.warning("⚠️ No emails found in the file.")

with tab3:
    st.subheader("🌐 Scrape Webpage Title")
    url = st.text_input("Enter a webpage URL", "https://www.python.org")
    if st.button("Scrape Title"):
        try:
            title = scrape_title(url)
            st.success(f"📄 Page Title: {title}")
        except Exception as e:
            st.error(f"❌ Error fetching page: {e}")
