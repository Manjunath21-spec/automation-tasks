# extract_emails.py
import re

print("📧 Email Extractor")

# Ask user for input and output file names
input_file = input("Enter input text file name (e.g., sample.txt): ").strip()
output_file = input("Enter output file name (e.g., emails.txt): ").strip()

try:
    # Read text from file
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    # Regex pattern to find emails
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, text)

    if emails:
        # Save extracted emails to output file
        with open(output_file, "w", encoding="utf-8") as f:
            for email in emails:
                f.write(email + "\n")

        print(f"✅ Found {len(emails)} email(s). Saved to '{output_file}'.")
    else:
        print("⚠️ No emails found in the file.")

except FileNotFoundError:
    print(f"❌ File '{input_file}' not found. Please check the filename and try again.")
