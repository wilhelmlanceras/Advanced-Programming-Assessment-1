import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

# load student txt
def load_students(filename="03-Students.txt"):
    data = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 6:
                    sid = int(parts[0])
                    name = parts[1].strip()
                    cw1 = int(parts[2])
                    cw2 = int(parts[3])
                    cw3 = int(parts[4])
                    exam = int(parts[5])
                    data.append([sid, name, cw1, cw2, cw3, exam])
    except FileNotFoundError:
        print(f"Error: Could not find {filename}. Please make sure it's in the same folder.")
    return data

# data
students = load_students()

# helper functions
def calculate_total_coursework(student):
    return student[2] + student[3] + student[4]

def calculate_overall_percentage(student):
    total_coursework = calculate_total_coursework(student)
    exam = student[5]
    overall = ((total_coursework + exam)/160)*100
    return round(overall, 2)

def assign_grade(percentage):
    if percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

def display_student_info(student):
    total = calculate_total_coursework(student)
    overall = calculate_overall_percentage(student)
    grade = assign_grade(overall)
    info = (f"Name: {student[1]}\n"
            f"ID: {student[0]}\n"
            f"Total Coursework: {total}\n"
            f"Exam Mark: {student[5]}\n"
            f"Overall %: {overall}%\n"
            f"Grade: {grade}")
    return info

def find_student_by_id(sid):
    for s in students:
        if s[0] == sid:
            return s
    return None

def find_student_by_name(name):
    for s in students:
        if s[1].lower() == name.lower():
            return s
    return None

# gui functions
def view_all():
    output.delete(1.0, tk.END)
    if not students:
        output.insert(tk.END, "No student records available.")
        return
    for s in students:
        output.insert(tk.END, display_student_info(s) + "\n--------------------\n")
    avg = round(sum(calculate_overall_percentage(s) for s in students)/len(students),2)
    output.insert(tk.END, f"Number of students: {len(students)}\nAverage %: {avg}%\n")

def view_individual():
    sid_or_name = simpledialog.askstring("Student Lookup", "Enter student ID or Name:")
    if not sid_or_name: 
        return
    if sid_or_name.isdigit():
        s = find_student_by_id(int(sid_or_name))
    else:
        s = find_student_by_name(sid_or_name)
    output.delete(1.0, tk.END)
    if s:
        output.insert(tk.END, display_student_info(s))
    else:
        output.insert(tk.END, "Student not found.")

def highest_student():
    if not students:
        messagebox.showinfo("Info","No student records available.")
        return
    top = max(students, key=lambda x: calculate_overall_percentage(x))
    output.delete(1.0, tk.END)
    output.insert(tk.END, "Student with highest overall mark:\n")
    output.insert(tk.END, display_student_info(top))

def lowest_student():
    if not students:
        messagebox.showinfo("Info","No student records available.")
        return
    low = min(students, key=lambda x: calculate_overall_percentage(x))
    output.delete(1.0, tk.END)
    output.insert(tk.END, "Student with lowest overall mark:\n")
    output.insert(tk.END, display_student_info(low))

def add_student():
    sid = simpledialog.askinteger("Add Student","Enter student ID:")
    if find_student_by_id(sid):
        messagebox.showerror("Error","Student ID already exists.")
        return
    name = simpledialog.askstring("Add Student","Enter student name:")
    cw1 = simpledialog.askinteger("Add Student","Enter CW1 mark:")
    cw2 = simpledialog.askinteger("Add Student","Enter CW2 mark:")
    cw3 = simpledialog.askinteger("Add Student","Enter CW3 mark:")
    exam = simpledialog.askinteger("Add Student","Enter Exam mark:")
    students.append([sid,name,cw1,cw2,cw3,exam])
    messagebox.showinfo("Success","Student added successfully.")

def delete_student():
    sid = simpledialog.askinteger("Delete Student","Enter student ID:")
    s = find_student_by_id(sid)
    if s:
        students.remove(s)
        messagebox.showinfo("Success","Student deleted successfully.")
    else:
        messagebox.showerror("Error","Student not found.")

def update_student():
    sid = simpledialog.askinteger("Update Student","Enter student ID:")
    s = find_student_by_id(sid)
    if not s:
        messagebox.showerror("Error","Student not found.")
        return
    name = simpledialog.askstring("Update Student",f"Name [{s[1]}]:")
    cw1 = simpledialog.askstring("Update Student",f"CW1 [{s[2]}]:")
    cw2 = simpledialog.askstring("Update Student",f"CW2 [{s[3]}]:")
    cw3 = simpledialog.askstring("Update Student",f"CW3 [{s[4]}]:")
    exam = simpledialog.askstring("Update Student",f"Exam [{s[5]}]:")
    if name: s[1] = name
    if cw1: s[2] = int(cw1)
    if cw2: s[3] = int(cw2)
    if cw3: s[4] = int(cw3)
    if exam: s[5] = int(exam)
    messagebox.showinfo("Success","Student updated successfully.")

def sort_students():
    order = simpledialog.askinteger("Sort Students","1 for Ascending, 2 for Descending:")
    reverse = True if order==2 else False
    students.sort(key=lambda x: calculate_overall_percentage(x), reverse=reverse)
    messagebox.showinfo("Sorted","Students sorted successfully.")

# setup
root = tk.Tk()
root.title("Student Manager")

frame = tk.Frame(root)
frame.pack(pady=10)

btn1 = tk.Button(frame,text="View All Students",width=25,command=view_all)
btn1.grid(row=0,column=0,pady=2)
btn2 = tk.Button(frame,text="View Individual Student",width=25,command=view_individual)
btn2.grid(row=1,column=0,pady=2)
btn3 = tk.Button(frame,text="Highest Overall",width=25,command=highest_student)
btn3.grid(row=2,column=0,pady=2)
btn4 = tk.Button(frame,text="Lowest Overall",width=25,command=lowest_student)
btn4.grid(row=3,column=0,pady=2)
btn5 = tk.Button(frame,text="Sort Students",width=25,command=sort_students)
btn5.grid(row=4,column=0,pady=2)
btn6 = tk.Button(frame,text="Add Student",width=25,command=add_student)
btn6.grid(row=5,column=0,pady=2)
btn7 = tk.Button(frame,text="Delete Student",width=25,command=delete_student)
btn7.grid(row=6,column=0,pady=2)
btn8 = tk.Button(frame,text="Update Student",width=25,command=update_student)
btn8.grid(row=7,column=0,pady=2)
btn9 = tk.Button(frame,text="Exit",width=25,command=root.destroy)
btn9.grid(row=8,column=0,pady=5)

output = tk.Text(root,height=25,width=70)
output.pack(pady=10)

root.mainloop()