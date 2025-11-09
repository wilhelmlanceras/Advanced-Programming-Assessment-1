import tkinter as tk

root = tk.Tk()
root.title("GUI Pack Example")
root.geometry("400x300")

left_frame = tk.Frame(root, highlightthickness=5, highlightbackground="#808080")
left_frame.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=5)

right_frame = tk.Frame(root, highlightthickness=5, highlightbackground="#808080")
right_frame.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH, padx=5)

label_A = tk.Label(left_frame, text="A", bg="#2c3e50", fg="white", font=("Helvetica", 16))
label_A.pack(side=tk.TOP, expand=True, fill=tk.BOTH)

label_B = tk.Label(left_frame, text="B", bg="white", fg="black", font=("Helvetica", 16))
label_B.pack(side=tk.BOTTOM, expand=True, fill=tk.BOTH)

label_C = tk.Label(right_frame, text="C", bg="white", fg="black", font=("Helvetica", 16))
label_C.pack(side=tk.TOP, expand=True, fill=tk.BOTH)

label_D = tk.Label(right_frame, text="D", bg="#2c3e50", fg="white", font=("Helvetica", 16))
label_D.pack(side=tk.BOTTOM, expand=True, fill=tk.BOTH)

root.mainloop()