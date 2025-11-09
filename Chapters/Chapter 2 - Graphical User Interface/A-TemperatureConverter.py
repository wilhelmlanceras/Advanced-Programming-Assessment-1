import tkinter as tk

# window
window = tk.Tk()
window.title("Temperature Converter")
window.geometry("350x250")
window.configure(bg="lightblue")
window.resizable(False, False)

# label
tk.Label(window, text="Enter temperature:", bg="lightblue", font=("Arial", 11)).pack(pady=10)
temp_entry = tk.Entry(window)
temp_entry.pack(pady=5)

# result
result_label = tk.Label(window, text="Result will show here", bg="lightblue", font=("Arial", 11, "bold"))
result_label.pack(pady=15)

# convert to celsius
def to_celsius():
    try:
        f = float(temp_entry.get())
        c = (f - 32) * 5 / 9
        result_label.config(text=f"{f}°F = {round(c, 2)}°C")
    except ValueError:
        result_label.config(text="Enter a valid number")

# convert to fahrenheit
def to_fahrenheit():
    try:
        c = float(temp_entry.get())
        f = (c * 9 / 5) + 32
        result_label.config(text=f"{c}°C = {round(f, 2)}°F")
    except ValueError:
        result_label.config(text="Enter a valid number")

# buttons
btn_frame = tk.Frame(window, bg="lightblue")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="To Celsius", width=12, command=to_celsius).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="To Fahrenheit", width=12, command=to_fahrenheit).grid(row=0, column=1, padx=10)

window.mainloop()