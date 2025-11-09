import tkinter as tk

# make the window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("350x300")
window.configure(bg="pink")
window.resizable(False, False)

# first number
tk.Label(window, text="First number:", bg="pink", font=("Arial", 11)).pack(pady=5)
num1_entry = tk.Entry(window)
num1_entry.pack(pady=5)

# second number
tk.Label(window, text="Second number:", bg="pink", font=("Arial", 11)).pack(pady=5)
num2_entry = tk.Entry(window)
num2_entry.pack(pady=5)

# where the answer shows
result_label = tk.Label(window, text="Result will show here", bg="pink", font=("Arial", 11, "bold"))
result_label.pack(pady=10)

# do the math when button is clicked
def calculate(op):
    try:
        n1 = float(num1_entry.get())
        n2 = float(num2_entry.get())

        if op == "+":
            result = n1 + n2
        elif op == "-":
            result = n1 - n2
        elif op == "*":
            result = n1 * n2
        elif op == "/":
            if n2 != 0:
                result = n1 / n2
            else:
                result = "Can't divide by zero"
        elif op == "%":
            if n2 != 0:
                result = n1 % n2
            else:
                result = "Can't do modulo by zero"

        result_label.config(text="Result: " + str(result))
    except ValueError:
        result_label.config(text="Enter valid numbers!")

# button area
btn_frame = tk.Frame(window, bg="pink")
btn_frame.pack(pady=10)

# buttons
tk.Button(btn_frame, text="+", width=6, command=lambda: calculate("+")).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="-", width=6, command=lambda: calculate("-")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="*", width=6, command=lambda: calculate("*")).grid(row=0, column=2, padx=5, pady=5)
tk.Button(btn_frame, text="/", width=6, command=lambda: calculate("/")).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="%", width=6, command=lambda: calculate("%")).grid(row=1, column=1, padx=5, pady=5)

# keep it running
window.mainloop()