import tkinter as tk

# function to count letters
def count_chars():
    text = entry_text.get()
    vowels = "aeiouAEIOU"
    num_vowels = sum(1 for c in text if c in vowels)
    num_letters = sum(1 for c in text if c.isalpha())
    num_consonants = num_letters - num_vowels
    num_special = len(text) - num_letters
    label_result.config(text=f"Total letters: {num_letters}\nVowels: {num_vowels}\nConsonants: {num_consonants}\nSpecial chars: {num_special}")

# main window
window = tk.Tk()
window.title("Character Counter")
window.geometry("400x250")
window.configure(bg="#e0f7fa")

# instruction label
tk.Label(window, text="Enter text:", bg="#e0f7fa", font=("Arial", 12)).pack(pady=10)

# text entry
entry_text = tk.Entry(window, width=30, font=("Arial", 12))
entry_text.pack(pady=5)

# button to count
tk.Button(window, text="Count", command=count_chars, bg="#80deea", font=("Arial", 11)).pack(pady=10)

# result display
label_result = tk.Label(window, text="", bg="#e0f7fa", font=("Arial", 12, "bold"))
label_result.pack(pady=10)

window.mainloop()