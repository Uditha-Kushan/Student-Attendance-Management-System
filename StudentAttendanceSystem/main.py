
import tkinter as tk
from tkinter import messagebox, ttk
import database

# Database Setup
database.create_table()
database.create_attendance_table()

# Main Window
root = tk.Tk()
root.title("Student Attendance Management System")
root.geometry("950x650")
root.configure(bg="#111827")


# ---------------- FUNCTIONS ----------------

def load_students():
    for item in table.get_children():
        table.delete(item)

    students = database.get_students()

    for student in students:
        table.insert("", tk.END, values=student)


def search_and_filter():
    keyword = search_entry.get().strip().lower()
    selected_course = course_filter.get()

    if selected_course == "All Courses":
        students = database.get_students()
    else:
        students = database.filter_students_by_course(selected_course)

    if keyword:
        students = [
            student for student in students
            if keyword in str(student[1]).lower()
            or keyword in str(student[2]).lower()
        ]

    for item in table.get_children():
        table.delete(item)

    for student in students:
        table.insert("", tk.END, values=student)


def clear_fields():
    name_entry.delete(0, tk.END)
    id_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)


def register_student():
    name = name_entry.get().strip()
    student_id = id_entry.get().strip()
    course = course_entry.get().strip()

    if not name or not student_id or not course:
        messagebox.showwarning("Warning", "Fill all fields!")
        return

    try:
        database.add_student(name, student_id, course)

        messagebox.showinfo(
            "Success",
            "Student registered successfully!"
        )

        clear_fields()
        load_students()

    except Exception as error:
        messagebox.showerror("Error", str(error))


def select_student(event):
    selected = table.selection()

    if selected:
        values = table.item(selected[0], "values")

        clear_fields()

        name_entry.insert(0, values[1])
        id_entry.insert(0, values[2])
        course_entry.insert(0, values[3])


def update_student():
    name = name_entry.get().strip()
    student_id = id_entry.get().strip()
    course = course_entry.get().strip()

    if not name or not student_id or not course:
        messagebox.showwarning(
            "Warning",
            "Select a student first!"
        )
        return

    try:
        database.update_student(student_id, name, course)

        messagebox.showinfo(
            "Success",
            "Student updated successfully!"
        )

        clear_fields()
        load_students()

    except Exception as error:
        messagebox.showerror("Error", str(error))


def delete_student():
    student_id = id_entry.get().strip()

    if not student_id:
        messagebox.showwarning(
            "Warning",
            "Select a student first!"
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student?"
    )

    if confirm:
        try:
            database.delete_student(student_id)

            messagebox.showinfo(
                "Success",
                "Student deleted successfully!"
            )

            clear_fields()
            load_students()

        except Exception as error:
            messagebox.showerror("Error", str(error))


# ---------------- TITLE ----------------

tk.Label(
    root,
    text="Student Attendance Management System",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#111827"
).pack(pady=15)


# ---------------- STUDENT FORM ----------------

form = tk.Frame(root, bg="#111827")
form.pack(pady=10)

tk.Label(
    form, text="Student Name",
    fg="white", bg="#111827"
).grid(row=0, column=0, padx=5, pady=5)

name_entry = tk.Entry(form, width=25)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(
    form, text="Student ID",
    fg="white", bg="#111827"
).grid(row=1, column=0, padx=5, pady=5)

id_entry = tk.Entry(form, width=25)
id_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(
    form, text="Course",
    fg="white", bg="#111827"
).grid(row=2, column=0, padx=5, pady=5)

course_entry = tk.Entry(form, width=25)
course_entry.grid(row=2, column=1, padx=5, pady=5)


# ---------------- SEARCH SECTION ----------------

search_frame = tk.Frame(root, bg="#111827")
search_frame.pack(fill="x", padx=20, pady=10)

tk.Label(
    search_frame,
    text="Search Student:",
    font=("Arial", 11, "bold"),
    fg="white",
    bg="#111827"
).pack(side="left", padx=5)

search_entry = tk.Entry(
    search_frame,
    font=("Arial", 12),
    width=20
)
search_entry.pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="SEARCH",
    bg="#2563EB",
    fg="white",
    command=search_and_filter
).pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="SHOW ALL",
    bg="#374151",
    fg="white",
    command=load_students
).pack(side="left", padx=5)

course_filter = tk.StringVar(value="All Courses")

course_dropdown = tk.OptionMenu(
    search_frame,
    course_filter,
    "All Courses",
    "ICT",
    "IT",
    "Software Engineering",
    command=lambda selected: search_and_filter()
)

course_dropdown.config(
    bg="#374151",
    fg="white",
    font=("Arial", 10),
    width=18
)

course_dropdown.pack(side="left", padx=10)


# ---------------- STUDENT TABLE ----------------

table = ttk.Treeview(
    root,
    columns=("ID", "Name", "Student ID", "Course"),
    show="headings"
)

for column in ("ID", "Name", "Student ID", "Course"):
    table.heading(column, text=column)
    table.column(column, width=150)

table.pack(pady=20, fill="x", padx=20)

table.bind("<<TreeviewSelect>>", select_student)


# ---------------- BUTTONS ----------------

buttons = tk.Frame(root, bg="#111827")
buttons.pack(pady=10)

tk.Button(
    buttons,
    text="Register Student",
    command=register_student,
    width=18
).grid(row=0, column=0, padx=5)

tk.Button(
    buttons,
    text="Update Student",
    command=update_student,
    width=18
).grid(row=0, column=1, padx=5)

tk.Button(
    buttons,
    text="Delete Student",
    command=delete_student,
    width=18
).grid(row=0, column=2, padx=5)

tk.Button(
    buttons,
    text="Clear Fields",
    command=clear_fields,
    width=18
).grid(row=0, column=3, padx=5)


# ---------------- START APPLICATION ----------------

load_students()

root.mainloop()
