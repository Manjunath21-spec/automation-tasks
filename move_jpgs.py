import os
import shutil

print("📂 Move .jpg files")

# Ask user for source and destination folders
source = input("Enter SOURCE folder path: ").strip()
destination = input("Enter DESTINATION folder path: ").strip()

# Make destination if it doesn't exist
os.makedirs(destination, exist_ok=True)

moved_count = 0

# Loop through files in source
for file in os.listdir(source):
    if file.endswith(".jpg"):  # ✅ only .jpg files
        shutil.move(os.path.join(source, file), os.path.join(destination, file))
        moved_count += 1

print(f"✅ Moved {moved_count} .jpg file(s) from '{os.path.abspath(source)}' to '{os.path.abspath(destination)}'.")

