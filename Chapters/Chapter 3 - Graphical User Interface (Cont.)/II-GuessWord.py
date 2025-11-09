import tkinter as tk
from tkinter import messagebox
import random

# list
words = ["python", "html", "javascript", "bootstrap", "tkinter", "css", "text"]
score = 0

# function
def shuffle_word(word):
    shuffled = list(word)
    random.shuffle(shuffled)
    return "".join(shuffled)

def next_word():
    global current_word, shuffled_word
    if not words:
        messagebox.showinfo("Game Over", f"Your final score is: {score}")
        root.destroy()
        return
    current_word = random.choice(words)
    shuffled_word = shuffle_word(current_word)
    word_label.config(text=shuffled_word)
    guess_entry.delete(0, tk.END)

def check_guess():
    global score
    guess = guess_entry.get().lower()
    if guess == current_word:
        score += 1
        messagebox.showinfo("Correct!", f"Good job! Score: {score}")
        words.remove(current_word)
        next_word()
    else:
        messagebox.showerror("Incorrect", "Try again!")

# set up
root = tk.Tk()
root.title("Guess the Word")
root.geometry("400x250")
root.config(bg="#ffe6e6")

tk.Label(root, text="Guess the Word Game", font=("Arial", 16, "bold"), bg="#ffe6e6").pack(pady=10)

word_label = tk.Label(root, text="", font=("Arial", 20, "bold"), bg="#ffe6e6", fg="blue")
word_label.pack(pady=15)

tk.Label(root, text="Enter your guess:", bg="#ffe6e6", font=("Arial", 12)).pack()
guess_entry = tk.Entry(root, font=("Arial", 12))
guess_entry.pack(pady=5)

tk.Button(root, text="Check", font=("Arial", 12), bg="#ff9933", command=check_guess).pack(pady=10)
tk.Button(root, text="Next Word", font=("Arial", 12), bg="#99ccff", command=next_word).pack()

current_word = ""
shuffled_word = ""
next_word()

root.mainloop()