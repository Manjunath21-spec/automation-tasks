# 🤖 Automation Suite (Streamlit)

A simple **Automation Suite** built with **Python + Streamlit**.  
It includes 3 useful automation tasks:

✅ Move all `.jpg` files from one folder to another  
✅ Extract all email addresses from a text file  
✅ Scrape the title of a webpage  

---

## 🚀 Run Locally

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Manjunath21-spec/automation-tasks.git
cd automation-tasks
2️⃣ Create Virtual Environment
python -m venv .venv
.venv\Scripts\activate   # On Windows
source .venv/bin/activate # On Mac/Linux

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Streamlit App
streamlit run app.py


Now open 👉 http://localhost:8501 in your browser.

📂 Features
📂 Move JPG Files

Enter source and destination folder paths.

Moves all .jpg files automatically.

Creates destination folder if not exists.

📧 Extract Emails

Upload a .txt file.

Extracts all email addresses inside.

Displays them in a text area.

🌐 Scrape Webpage Title

Enter a webpage URL.

Fetches and displays the page title.