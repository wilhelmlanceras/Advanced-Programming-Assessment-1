import tkinter as tk

# convert text to uppercase
def to_upper():
    text = entry_text.get()
    label_result.config(text=text.upper())

# main window
window = tk.Tk()
window.title("Uppercase Converter")
window.geometry("350x200")
window.config(bg="#fce4ec")

# instruction label
tk.Label(window, text="Enter text:", bg="#fce4ec", font=("Arial", 12)).pack(pady=10)

# entry widget
entry_text = tk.Entry(window, width=25, font=("Arial", 12))
entry_text.pack(pady=5)

# button to convert
tk.Button(window, text="Convert", command=to_upper, bg="#f8bbd0", font=("Arial", 11)).pack(pady=10)

# result label
label_result = tk.Label(window, text="", bg="#fce4ec", font=("Arial", 12, "bold"))
label_result.pack(pady=10)

window.mainloop()