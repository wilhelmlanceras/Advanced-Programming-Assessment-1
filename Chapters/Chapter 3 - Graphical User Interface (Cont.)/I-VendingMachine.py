import tkinter as tk
from tkinter import messagebox

# --- Vending machine data ---
items = {
    "Chips": {"price": 2.0, "stock": 10},
    "Chocolate": {"price": 1.5, "stock": 10},
    "Cookies": {"price": 2.5, "stock": 10},
    "Soda": {"price": 1.0, "stock": 10},
    "Juice": {"price": 1.2, "stock": 10}
}

selected_items = {}

# --- Functions ---
def update_selection(item):
    if item in selected_items:
        selected_items[item] += 1
    else:
        selected_items[item] = 1
    total_var.set(f"Total: ${calculate_total():.2f}")

def calculate_total():
    total = 0
    for item, quantity in selected_items.items():
        total += items[item]["price"] * quantity
    return total

def finalize_purchase():
    if not selected_items:
        messagebox.showwarning("No Selection", "Please select at least one item!")
        return

    total = calculate_total()
    try:
        payment = float(payment_entry.get())
    except:
        messagebox.showerror("Invalid Payment", "Enter a valid number!")
        return

    if payment < total:
        messagebox.showerror("Insufficient Payment", f"You need ${total:.2f}!")
        return

    # Reduce stock
    for item, qty in selected_items.items():
        if items[item]["stock"] < qty:
            messagebox.showerror("Out of Stock", f"Sorry, not enough {item}!")
            return
        items[item]["stock"] -= qty

    change = payment - total

    # Display summary
    summary = "Your Purchase:\n"
    for item, qty in selected_items.items():
        summary += f"{item} x{qty} - ${items[item]['price']*qty:.2f}\n"
    summary += f"\nTotal Paid: ${payment:.2f}\nChange: ${change:.2f}"
    messagebox.showinfo("Purchase Summary", summary)

    # Reset
    selected_items.clear()
    total_var.set("Total: $0.00")
    payment_entry.delete(0, tk.END)

def add_item(item):
    if items[item]["stock"] <= 0:
        messagebox.showerror("Out of Stock", f"{item} is out of stock!")
        return
    update_selection(item)

# --- GUI Setup ---
root = tk.Tk()
root.title("Tkinter Vending Machine")
root.geometry("400x500")
root.config(bg="#ccffcc")

tk.Label(root, text="Welcome to Wilhelm's Vending Machine", bg="#ccffcc", font=("Arial", 16, "bold")).pack(pady=10)

# Buttons for items
frame_items = tk.Frame(root, bg="#ccffcc")
frame_items.pack(pady=10)

for i, item in enumerate(items.keys()):
    tk.Button(frame_items, text=f"{item} (${items[item]['price']})", width=15, 
              command=lambda i=item: add_item(i)).grid(row=i, column=0, padx=5, pady=5)

# Total display
total_var = tk.StringVar(value="Total: $0.00")
tk.Label(root, textvariable=total_var, bg="#ccffcc", font=("Arial", 14)).pack(pady=10)

# Payment entry
tk.Label(root, text="Enter Payment ($):", bg="#ccffcc", font=("Arial", 12)).pack()
payment_entry = tk.Entry(root)
payment_entry.pack(pady=5)

# Finalize button
tk.Button(root, text="Purchase", bg="#ff9933", font=("Arial", 12), command=finalize_purchase).pack(pady=15)

root.mainloop()