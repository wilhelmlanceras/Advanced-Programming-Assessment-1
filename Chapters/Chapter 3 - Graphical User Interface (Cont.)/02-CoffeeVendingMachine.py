import tkinter as tk
from tkinter import messagebox

# Coffee items with price and stock
coffee_items = {
    "Espresso": {"price": 2.5, "stock": 5},
    "Latte": {"price": 3.0, "stock": 5},
    "Cappuccino": {"price": 3.5, "stock": 5},
    "Mocha": {"price": 4.0, "stock": 5}
}

# Extra options
sugars = ["No sugar", "1 tsp", "2 tsp", "3 tsp"]
milks = ["No milk", "Regular", "Soy", "Almond"]

# Suggestion logic (optional)
suggestions = {
    "Espresso": ["Latte", "Mocha"],
    "Latte": ["Cappuccino", "Mocha"],
    "Cappuccino": ["Latte", "Mocha"],
    "Mocha": ["Latte", "Cappuccino"]
}

# function to process order
def place_order():
    coffee = coffee_var.get()
    sugar = sugar_var.get()
    milk = milk_var.get()

    if not coffee:
        messagebox.showwarning("No Selection", "Please select a coffee type!")
        return

    # check stock
    if coffee_items[coffee]["stock"] <= 0:
        messagebox.showinfo("Out of Stock", f"Sorry, {coffee} is out of stock!")
        return

    try:
        payment = float(entry_payment.get())
    except ValueError:
        messagebox.showwarning("Invalid Payment", "Enter a valid number!")
        return

    price = coffee_items[coffee]["price"]

    if payment < price:
        messagebox.showinfo("Payment Error", f"Not enough money! {coffee} costs ${price:.2f}")
        return

    # deduct stock
    coffee_items[coffee]["stock"] -= 1
    change = payment - price

    # message to user
    order_msg = f"You ordered {coffee} with {sugar} sugar and {milk} milk.\nPayment: ${payment:.2f}\nChange: ${change:.2f}\nRemaining {coffee} stock: {coffee_items[coffee]['stock']}"
    
    # show suggestion
    order_msg += f"\nYou might also like: {', '.join(suggestions[coffee])}"
    
    messagebox.showinfo("Order Confirmed", order_msg)

# GUI setup
window = tk.Tk()
window.title("Coffee Vending Machine")
window.geometry("400x400")
window.config(bg="#f5f5dc")

# Coffee selection
tk.Label(window, text="Select Coffee Type:", bg="#f5f5dc", font=("Arial", 12, "bold")).pack(pady=5)
coffee_var = tk.StringVar()
for c in coffee_items.keys():
    tk.Radiobutton(window, text=f"{c} (${coffee_items[c]['price']})", variable=coffee_var, value=c, bg="#f5f5dc").pack(anchor="w")

# Sugar option
tk.Label(window, text="Sugar:", bg="#f5f5dc").pack(pady=5)
sugar_var = tk.StringVar(value=sugars[0])
tk.OptionMenu(window, sugar_var, *sugars).pack()

# Milk option
tk.Label(window, text="Milk:", bg="#f5f5dc").pack(pady=5)
milk_var = tk.StringVar(value=milks[0])
tk.OptionMenu(window, milk_var, *milks).pack()

# Payment
tk.Label(window, text="Enter payment ($):", bg="#f5f5dc").pack(pady=5)
entry_payment = tk.Entry(window)
entry_payment.pack(pady=5)

# Place order button
tk.Button(window, text="Place Order", command=place_order, bg="#d4af37").pack(pady=10)

window.mainloop()