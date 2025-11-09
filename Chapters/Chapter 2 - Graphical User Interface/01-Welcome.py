import tkinter as tk

# window
window = tk.Tk()
window.title("Welcome Tkinter")

# set size
window.geometry("400x200")

# no resizing
window.resizable(False, False)

# background color
window.configure(bg="lightcoral")

# welcome label
label = tk.Label(window, text="Welcome Kabayan!", font=("Arial", 16, "bold"), bg="lightcoral")
label.pack(pady=60)

# show window
window.mainloop()