import tkinter as tk
from datetime import date

# calculate age
def calculate_age():
    dob_str = entry_dob.get()
    try:
        parts = list(map(int, dob_str.replace("-", "/").split("/")))
        if len(parts) != 3:
            raise ValueError
        if parts[0] > 12:
            day, month, year = parts
        else:
            month, day, year = parts
        dob = date(year, month, day)
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        label_result.config(text=f"Your age is {age} years")
    except Exception:
        label_result.config(text="Invalid date! Use DD/MM/YYYY")

# window
window = tk.Tk()
window.title("Age Calculator")
window.geometry("300x200")
window.config(bg="#f0f8ff")

# UI
tk.Label(window, text="Age Calculator", font=("Arial", 14, "bold"), bg="#f0f8ff").pack(pady=10)
tk.Label(window, text="Enter birth date (DD/MM/YYYY):", bg="#f0f8ff").pack()

entry_dob = tk.Entry(window, width=18, font=("Arial", 12))
entry_dob.pack(pady=5)

tk.Button(window, text="Calculate", command=calculate_age, bg="#add8e6").pack(pady=8)

label_result = tk.Label(window, text="", font=("Arial", 12, "bold"), bg="#f0f8ff")
label_result.pack(pady=10)

window.mainloop()