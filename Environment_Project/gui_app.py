import tkinter as tk
from tkinter import messagebox
import os
import json

# ---------------- LOAD CONFIG ----------------
def load_config():
    try:
        with open("config.json") as f:
            return json.load(f)
    except FileNotFoundError:
        messagebox.showerror("Error", "config.json not found!")
        return None

# ---------------- CHECK ENV ----------------
def check_environment():
    config = load_config()
    if not config:
        return

    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "=== ENVIRONMENT CHECK ===\n\n")

    for var in config["env_variables"]:
        if os.environ.get(var):
            output_box.insert(tk.END, f"{var} : OK\n")
        else:
            output_box.insert(tk.END, f"{var} : MISSING\n")

# ---------------- CHECK FILES ----------------
def check_files():
    config = load_config()
    if not config:
        return

    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "=== FILE CHECK ===\n\n")

    for file in config["files"]:
        if os.path.exists(file):
            output_box.insert(tk.END, f"{file} : FOUND\n")
        else:
            output_box.insert(tk.END, f"{file} : NOT FOUND\n")

# ---------------- GENERATE REPORT ----------------
def generate_report():
    config = load_config()
    if not config:
        return

    try:
        output_box.delete(1.0, tk.END)
        output_box.insert(tk.END, "=== REPORT GENERATED ===\n\n")

        with open("report.txt", "w") as r:

            # Environment Check
            r.write("Environment Check:\n")
            output_box.insert(tk.END, "Environment Check:\n")

            for var in config["env_variables"]:
                status = "OK" if os.environ.get(var) else "MISSING"
                line = f"{var}: {status}\n"

                r.write(line)
                output_box.insert(tk.END, line)

            # File Check
            r.write("\nFile Check:\n")
            output_box.insert(tk.END, "\nFile Check:\n")

            for file in config["files"]:
                status = "FOUND" if os.path.exists(file) else "NOT FOUND"
                line = f"{file}: {status}\n"

                r.write(line)
                output_box.insert(tk.END, line)

        messagebox.showinfo("Success", "Report Generated Successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- GUI DESIGN ----------------
root = tk.Tk()
root.title("Environment & File Validator")
root.geometry("500x420")
root.configure(bg="#1e1e1e")

title = tk.Label(root, text="Validator Tool",
                 font=("Arial", 16, "bold"),
                 fg="white", bg="#1e1e1e")
title.pack(pady=10)

btn_env = tk.Button(root, text="Check Environment",
                    command=check_environment,
                    width=20, bg="#4CAF50", fg="white")
btn_env.pack(pady=5)

btn_file = tk.Button(root, text="Check Files",
                     command=check_files,
                     width=20, bg="#2196F3", fg="white")
btn_file.pack(pady=5)

btn_report = tk.Button(root, text="Generate Report",
                       command=generate_report,
                       width=20, bg="#FF9800", fg="white")
btn_report.pack(pady=5)

# OUTPUT BOX (IMPORTANT - defined before use)
global output_box
output_box = tk.Text(root, height=12, width=55)
output_box.pack(pady=10)

root.mainloop()