import tkinter as tk

# window
window = tk.Tk()
window.title("Login Page")
window.geometry("350x200")
window.configure(bg="orange")
window.resizable(False, False)

# username
tk.Label(window, text="Username:", bg="orange", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10)
username_entry = tk.Entry(window)
username_entry.grid(row=0, column=1, padx=10, pady=10)

# password
tk.Label(window, text="Password:", bg="orange", font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=10)
password_entry = tk.Entry(window, show="*")
password_entry.grid(row=1, column=1, padx=10, pady=10)

# login button
login_button = tk.Button(window, text="Login", font=("Arial", 11, "bold"), bg="white")
login_button.grid(row=2, column=0, columnspan=2, pady=20)

window.mainloop()