import os

print("=== ENVIRONMENT CHECK ===")
print(os.environ.get("PATH"))

print("\n=== FILE CHECK ===")
files = ["data.txt"]

for f in files:
    print(f, "Exists" if os.path.exists(f) else "Missing")