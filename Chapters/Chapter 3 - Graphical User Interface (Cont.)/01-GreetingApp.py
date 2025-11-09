import tkinter as tk

# function to update greeting
def update_greeting():
    name = entry_name.get().strip()
    color = color_var.get()
    if name:
        label_greeting.config(text=f"Hello, {name}!", fg=color)

# main window
window = tk.Tk()
window.title("Greeting App")
window.geometry("400x250")
window.config(bg="#f0f0f0")

# Input frame
input_frame = tk.Frame(window, bg="#d1e7dd", padx=10, pady=10)
input_frame.pack(fill="x", pady=10)

# title label
tk.Label(input_frame, text="Enter your name", font=("Arial", 12, "bold"), fg="blue", bg="#d1e7dd").pack(pady=5)

# entry for name
entry_name = tk.Entry(input_frame, font=("Arial", 12))
entry_name.pack(pady=5)

# dropdown menu for color
color_var = tk.StringVar(value="black")
colors = ["red", "green", "blue", "purple", "orange"]
tk.OptionMenu(input_frame, color_var, *colors).pack(pady=5)

# button to update greeting
tk.Button(input_frame, text="Update Greeting", command=update_greeting, bg="#badbcc").pack(pady=5)

# Display frame
display_frame = tk.Frame(window, bg="#fff3cd", padx=10, pady=20)
display_frame.pack(fill="both", expand=True, pady=10)

# label to show greeting
label_greeting = tk.Label(display_frame, text="", font=("Arial", 14, "bold"), bg="#fff3cd")
label_greeting.pack(pady=20)

window.mainloop()