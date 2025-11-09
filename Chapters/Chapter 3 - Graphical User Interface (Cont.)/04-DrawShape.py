import tkinter as tk

# function to draw selected shape
def draw_shape():
    canvas.delete("all")  # clear previous drawings
    shape = shape_var.get()
    
    # default coordinates
    x1, y1, x2, y2 = 50, 50, 150, 150

    # get coordinates if entered
    try:
        x1 = int(entry_x1.get())
        y1 = int(entry_y1.get())
        x2 = int(entry_x2.get())
        y2 = int(entry_y2.get())
    except ValueError:
        pass  # if empty or invalid, use default

    if shape == "Rectangle":
        canvas.create_rectangle(x1, y1, x2, y2, fill="lightblue")
    elif shape == "Square":
        side = min(x2 - x1, y2 - y1)
        canvas.create_rectangle(x1, y1, x1+side, y1+side, fill="lightgreen")
    elif shape == "Oval":
        canvas.create_oval(x1, y1, x2, y2, fill="pink")
    elif shape == "Triangle":
        canvas.create_polygon(x1, y2, (x1+x2)//2, y1, x2, y2, fill="yellow")
    else:
        canvas.create_text(100, 100, text="Select a shape", font=("Arial", 14))

# main window
window = tk.Tk()
window.title("Draw Shape")
window.geometry("500x400")
window.config(bg="#f0f0f0")

# shape selection
tk.Label(window, text="Select Shape:", bg="#f0f0f0", font=("Arial", 12, "bold")).pack(pady=5)
shape_var = tk.StringVar()
shapes = ["Rectangle", "Square", "Oval", "Triangle"]
tk.OptionMenu(window, shape_var, *shapes).pack(pady=5)

# coordinate inputs (extension)
coord_frame = tk.Frame(window, bg="#f0f0f0")
coord_frame.pack(pady=5)
tk.Label(coord_frame, text="x1:").grid(row=0, column=0)
entry_x1 = tk.Entry(coord_frame, width=5)
entry_x1.grid(row=0, column=1)
tk.Label(coord_frame, text="y1:").grid(row=0, column=2)
entry_y1 = tk.Entry(coord_frame, width=5)
entry_y1.grid(row=0, column=3)
tk.Label(coord_frame, text="x2:").grid(row=1, column=0)
entry_x2 = tk.Entry(coord_frame, width=5)
entry_x2.grid(row=1, column=1)
tk.Label(coord_frame, text="y2:").grid(row=1, column=2)
entry_y2 = tk.Entry(coord_frame, width=5)
entry_y2.grid(row=1, column=3)

# draw button
tk.Button(window, text="Draw Shape", command=draw_shape, bg="#add8e6").pack(pady=10)

# canvas for drawing
canvas = tk.Canvas(window, width=400, height=200, bg="white")
canvas.pack(pady=10)

window.mainloop()