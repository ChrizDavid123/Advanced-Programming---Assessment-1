import tkinter as tk
from tkinter import messagebox, ttk

# load students from the studentMarks.txt file and process it into a list of dictionaries
def load_students(filename):
    students = []
    try:
        with open(filename, 'r', encoding='utf-8') as f: 
            lines = f.readlines() 
        num_students = int(lines[0].strip()) 
        for line in lines[1:]: 
            parts = [p.strip() for p in line.split(',')]
            student_id = int(parts[0])
            name = parts[1]
            marks = list(map(int, parts[2:]))
            coursework_total = sum(marks[:3])
            exam_mark = marks[3]
            overall_percentage = round(((coursework_total + exam_mark) / 160) * 100, 2) 
            grade = get_grade(overall_percentage) 
            students.append({ 
                'id': student_id, 
                'name': name, 
                'coursework': coursework_total, 
                'exam': exam_mark, 
                'percentage': overall_percentage, 
                'grade': grade 
            }) 
        if len(students) != num_students: 
            messagebox.showwarning("Warning: Student count mismatch.")
    except FileNotFoundError:
        messagebox.showerror('File not found. Please make sure "studentMarks.txt" exists.') 
    return students 

# determines the grade depending on the percentage
def get_grade(percentage): 
    if percentage >= 70:
        return 'A'
    elif percentage >= 60:
        return 'B'
    elif percentage >= 50:
        return 'C'
    elif percentage >= 40: 
        return 'D'
    else:
        return 'F'
    
# formats the student's data displaying their Name, Student Number, Coursework, etc.
def format_student(student):
    return (f"Name: {student['name']}\n"
            f"Student Number: {student['id']}\n"
            f"Coursework Mark: {student['coursework']}/60\n"
            f"Exam Mark: {student['exam']}/100\n"
            f"Overall Percentage: {student['percentage']}%\n"
            f"Grade: {student['grade']}\n")

# displays all the students details and class average
def show_all():
    output_box.delete("1.0", tk.END)
    total_percentage = 0
    for s in students:
        output_box.insert(tk.END, format_student(s) + "\n")
        total_percentage += s['percentage']
    avg = total_percentage / len(students)
    output_box.insert(tk.END, f"Total Students: {len(students)}\n Average Percentage: {avg:.2f}%\n")

# Displays the details of the selected student
def show_individual(): 
    selection = student_listbox.curselection()
    if not selection:
        messagebox.showwarning("Select Student", "Please select a student from the list.")
        return
    index = selection[0]
    student = students[index]
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, format_student(student))

# Displays the student with the highest score
def show_highest():
    top_student = max(students, key=lambda s: s['percentage'])
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "=== Highest Scoring Student ===\n\n")
    output_box.insert(tk.END, format_student(top_student))

# Displays the student with the lowest score
def show_lowest():
    low_student = min(students, key=lambda s: s['percentage'])
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "=== Lowest Scoring Student ===\n\n")
    output_box.insert(tk.END, format_student(low_student))

students = load_students("studentMarks.txt")

# ----- Tkinter GUI Setup -----
root = tk.Tk()
root.title('Student Manager')
root.geometry('700x500')
root.config(bg='#FFFFC7')

# Frame setup
left_frame = tk.Frame(root, bg='#FFFFC7')
left_frame.pack(side='left', fill='y', padx=10, pady=10)
right_frame = tk.Frame(root, bg='white')
right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)

# Left Frame setup for the buttons
tk.Label(left_frame, text='Students', bg='#FFFFC7', font=('Arial', 12, 'bold')).pack()

# Displays a box containing the list of students
student_listbox = tk.Listbox(left_frame, height=15, width=25)
student_listbox.pack(pady=5)
for s in students:
    student_listbox.insert(tk.END, f"{s['name']} ({s['id']})")

# Displays button to view all students
btn_all = tk.Button(left_frame, text='View All', width=20, command=show_all)
btn_all.pack(pady=3)

# Displays button that views the selected student
btn_one = tk.Button(left_frame, text="View Individual", width=20, command=show_individual)
btn_one.pack(pady=3)

# Displays button that views the student with the highest score
btn_high = tk.Button(left_frame, text="Highest Score", width=20, command=show_highest)
btn_high.pack(pady=3)

# Displays button that views the student with the lowest score
btn_low = tk.Button(left_frame, text='Lowest Score', width=20, command=show_lowest)
btn_low.pack(pady=3)

# Displays the output box depending on what button or command the user wants the program to display 
output_box = tk.Text(right_frame, wrap='word', font=('Consolas', 11))
output_box.pack(fill='both', expand=True)

# Initiating the main event loop 
root.mainloop()
