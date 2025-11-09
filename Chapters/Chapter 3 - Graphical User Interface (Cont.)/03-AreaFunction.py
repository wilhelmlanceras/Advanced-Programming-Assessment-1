import tkinter as tk
from tkinter import ttk
import math

# functions to calculate areas
def area_circle():
    try:
        r = float(entry_radius.get())
        area = math.pi * r**2
        label_result_circle.config(text=f"Area: {area:.2f}")
    except ValueError:
        label_result_circle.config(text="Enter a valid number!")

def area_square():
    try:
        side = float(entry_side.get())
        area = side**2
        label_result_square.config(text=f"Area: {area:.2f}")
    except ValueError:
        label_result_square.config(text="Enter a valid number!")

def area_rectangle():
    try:
        l = float(entry_length.get())
        w = float(entry_width.get())
        area = l * w
        label_result_rectangle.config(text=f"Area: {area:.2f}")
    except ValueError:
        label_result_rectangle.config(text="Enter valid numbers!")

# main window
window = tk.Tk()
window.title("Area Calculator")
window.geometry("400x300")

# tabbed interface
tab_control = ttk.Notebook(window)

# circle tab
tab_circle = ttk.Frame(tab_control)
tab_control.add(tab_circle, text="Circle")
tk.Label(tab_circle, text="Radius:").pack(pady=5)
entry_radius = tk.Entry(tab_circle)
entry_radius.pack(pady=5)
tk.Button(tab_circle, text="Calculate Area", command=area_circle).pack(pady=5)
label_result_circle = tk.Label(tab_circle, text="")
label_result_circle.pack(pady=5)

# square tab
tab_square = ttk.Frame(tab_control)
tab_control.add(tab_square, text="Square")
tk.Label(tab_square, text="Side length:").pack(pady=5)
entry_side = tk.Entry(tab_square)
entry_side.pack(pady=5)
tk.Button(tab_square, text="Calculate Area", command=area_square).pack(pady=5)
label_result_square = tk.Label(tab_square, text="")
label_result_square.pack(pady=5)

# rectangle tab
tab_rectangle = ttk.Frame(tab_control)
tab_control.add(tab_rectangle, text="Rectangle")
tk.Label(tab_rectangle, text="Length:").pack(pady=5)
entry_length = tk.Entry(tab_rectangle)
entry_length.pack(pady=5)
tk.Label(tab_rectangle, text="Width:").pack(pady=5)
entry_width = tk.Entry(tab_rectangle)
entry_width.pack(pady=5)
tk.Button(tab_rectangle, text="Calculate Area", command=area_rectangle).pack(pady=5)
label_result_rectangle = tk.Label(tab_rectangle, text="")
label_result_rectangle.pack(pady=5)

tab_control.pack(expand=1, fill="both")

window.mainloop()