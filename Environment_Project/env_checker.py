import os

print("Checking Environment Variables...\n")

# List of important variables
variables = ["PATH", "HOME", "USERNAME"]

for var in variables:
    value = os.environ.get(var)
    
    if value:
        print(f"{var} is set → {value}")
    else:
        print(f"{var} is NOT set")