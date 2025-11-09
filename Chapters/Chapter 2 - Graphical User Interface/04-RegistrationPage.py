import tkinter as tk
from tkinter import ttk, messagebox

def submit_form():
    data = {
        "Name": name_entry.get(),
        "Mobile": mobile_entry.get(),
        "Email": email_entry.get(),
        "Address": address_entry.get("1.0", tk.END).strip(),
        "Gender": gender_var.get(),
        "Course": course_var.get(),
        "Languages": [lang.get() for lang in lang_vars if lang.get() != 0],
        "English Skill": skill_var.get()
    }
    
    if not all([data["Name"], data["Mobile"], data["Email"], data["Address"], data["Gender"]]):
        messagebox.showerror("Error", "Please fill in all required fields.")
        return

    language_names = []
    if lang_vars[0].get() == 1: language_names.append("English")
    if lang_vars[1].get() == 1: language_names.append("Tagalog")
    if lang_vars[2].get() == 1: language_names.append("Hindi/Urdu")
    
    output = (
        f"--- Registration Data ---\n"
        f"Student Name: {data['Name']}\n"
        f"Mobile Number: {data['Mobile']}\n"
        f"Email ID: {data['Email']}\n"
        f"Home Address: {data['Address'][:50]}...\n"
        f"Gender: {data['Gender']}\n"
        f"Course Enrolled: {data['Course']}\n"
        f"Languages Known: {', '.join(language_names) if language_names else 'None'}\n"
        f"English Skill Rating (1-100): {data['English Skill']}\n"
    )
    messagebox.showinfo("Registration Successful", output)

def clear_form():
    name_entry.delete(0, tk.END)
    mobile_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete("1.0", tk.END)
    gender_var.set("Select Gender")
    course_var.set("BSC CC")
    skill_var.set(50)
    for lang in lang_vars:
        lang.set(0)

root = tk.Tk()
root.title("Student Registration")
root.geometry("600x800")
root.configure(bg="white")

gender_options = ["Select Gender", "Male", "Female", "Other"]
course_options = ["BSC CC", "BSC CY", "BSC PSY", "BA & BM"]

gender_var = tk.StringVar(value=gender_options[0])
course_var = tk.StringVar(value=course_options[0])
skill_var = tk.IntVar(value=50)

lang_vars = [tk.IntVar(), tk.IntVar(), tk.IntVar()]

main_frame = tk.Frame(root, bg="lightgray", padx=30, pady=20, bd=1, relief=tk.SOLID)
main_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, relwidth=0.95, relheight=0.95)

main_frame.grid_columnconfigure(0, weight=0)
main_frame.grid_columnconfigure(1, weight=1)

header_bg = "#2c3e50"
header_fg = "white"

header_title = tk.Label(main_frame, text="Student Management System", font=("Helvetica", 18, "bold"), fg=header_bg, bg="lightgray")
header_title.grid(row=0, column=0, columnspan=2, pady=(10, 0), sticky="w")

header_subtitle = tk.Label(main_frame, text="New Student Registration", font=("Helvetica", 14), fg=header_bg, bg="lightgray")
header_subtitle.grid(row=1, column=0, columnspan=2, pady=(0, 20), sticky="w")

row_counter = 2

def create_entry_row(label_text, row):
    tk.Label(main_frame, text=label_text, font=("Helvetica", 12), fg="#333333", bg="lightgray").grid(
        row=row, column=0, sticky="w", padx=5, pady=10
    )
    entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=1, relief=tk.SOLID)
    entry.grid(row=row, column=1, sticky="ew", padx=5, pady=10)
    return entry

name_entry = create_entry_row("Student Name", row_counter)
row_counter += 1

mobile_entry = create_entry_row("Mobile Number", row_counter)
row_counter += 1

email_entry = create_entry_row("Email Id", row_counter)
row_counter += 1

tk.Label(main_frame, text="Home Address", font=("Helvetica", 12), fg="#333333", bg="lightgray").grid(
    row=row_counter, column=0, sticky="nw", padx=5, pady=10
)
address_entry = tk.Text(main_frame, height=3, font=("Helvetica", 12), bd=1, relief=tk.SOLID)
address_entry.grid(row=row_counter, column=1, sticky="ew", padx=5, pady=10)
row_counter += 1

tk.Label(main_frame, text="Gender", font=("Helvetica", 12), fg="#333333", bg="lightgray").grid(
    row=row_counter, column=0, sticky="w", padx=5, pady=10
)
gender_combo = ttk.Combobox(main_frame, textvariable=gender_var, values=gender_options, state="readonly", font=("Helvetica", 12))
gender_combo.grid(row=row_counter, column=1, sticky="ew", padx=5, pady=10)
gender_combo.set(gender_options[0]) 
row_counter += 1

tk.Label(main_frame, text="Course Enrolled", font=("Helvetica", 12), fg="#333333", bg="lightgray").grid(
    row=row_counter, column=0, sticky="w", padx=5, pady=10
)
radio_frame = tk.Frame(main_frame, bg="lightgray")
radio_frame.grid(row=row_counter, column=1, sticky="w", padx=5, pady=10)

for i, course in enumerate(course_options):
    rb = tk.Radiobutton(radio_frame, text=course, variable=course_var, value=course, font=("Helvetica", 12), bg="lightgray", anchor="w")
    rb.grid(row=i, column=0, sticky="w")
row_counter += 1

tk.Label(main_frame, text="Languages known", font=("Helvetica", 12), fg="#333333", bg="lightgray").grid(
    row=row_counter, column=0, sticky="nw", padx=5, pady=10
)
check_frame = tk.Frame(main_frame, bg="lightgray")
check_frame.grid(row=row_counter, column=1, sticky="w", padx=5, pady=10)

languages = ["English", "Tagalog", "Hindi/Urdu"]
for i, lang in enumerate(languages):
    cb = tk.Checkbutton(check_frame, text=lang, variable=lang_vars[i], font=("Helvetica", 12), bg="lightgray", anchor="w")
    cb.grid(row=i // 2, column=i % 2, sticky="w", padx=10)

row_counter += 1

tk.Label(main_frame, text="Rate your English communication skills", font=("Helvetica", 12), fg="#333333", bg="lightgray").grid(
    row=row_counter, column=0, columnspan=2, sticky="w", padx=5, pady=(20, 5)
)
skill_scale = tk.Scale(main_frame, variable=skill_var, from_=0, to=100, orient=tk.HORIZONTAL, length=400, showvalue=0, bg="lightgray", highlightthickness=0, troughcolor="#9c9c9c")
skill_scale.grid(row=row_counter + 1, column=0, columnspan=2, sticky="ew", padx=5, pady=10)

row_counter += 2

button_frame = tk.Frame(main_frame, bg="lightgray")
button_frame.grid(row=row_counter, column=0, columnspan=2, pady=30, sticky="ew")
button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)

tk.Button(button_frame, text="Submit", command=submit_form, bg=header_bg, fg="lightgray", font=("Helvetica", 12, "bold"), width=15).grid(
    row=0, column=0, padx=10, sticky="e"
)

tk.Button(button_frame, text="Clear", command=clear_form, bg=header_bg, fg="lightgray", font=("Helvetica", 12, "bold"), width=15).grid(
    row=0, column=1, padx=10, sticky="w"
)

root.mainloop()