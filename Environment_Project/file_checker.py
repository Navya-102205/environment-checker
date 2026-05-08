import os

print("Checking Required Files...\n")

# List of files to check
files = ["data.txt", "config.json", "main.py"]

for file in files:
    if os.path.exists(file):
        print(f"{file} exists ✅")
    else:
        print(f"{file} NOT found ❌")