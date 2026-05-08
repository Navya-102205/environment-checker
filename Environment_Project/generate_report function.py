import os
os.startfile("report.txt")
output_box = None
def generate_report():
    config = load_config()
    if not config:
        return

    try:
        # Clear output box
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