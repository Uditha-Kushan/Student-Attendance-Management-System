
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import date
import database

database.create_table()
database.create_attendance_table()

root = tk.Tk()
root.title("Attendance Management")
root.geometry("750x500")

today = date.today().strftime("%Y-%m-%d")

tk.Label(
    root,
    text="Attendance Management",
    font=("Arial", 20, "bold")
).pack(pady=15)

tk.Label(
    root,
    text=f"Date: {today}",
    font=("Arial", 12)
).pack(pady=5)

table = ttk.Treeview(
    root,
    columns=("Student ID", "Name", "Course"),
    show="headings"
)

for column in ("Student ID", "Name", "Course"):
    table.heading(column, text=column)
    table.column(column, width=180)

table.pack(fill="x", padx=20, pady=15)


def load_students():
    for item in table.get_children():
        table.delete(item)

    for student in database.get_students():
        table.insert(
            "",
            tk.END,
            values=(student[2], student[1], student[3])
        )


def mark_attendance(status):
    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a student!"
        )
        return

    values = table.item(selected[0], "values")
    student_id = values[0]

    try:
        database.mark_attendance(
            student_id,
            today,
            status
        )

        messagebox.showinfo(
            "Success",
            f"Attendance marked as {status}!"
        )

        load_attendance()

    except Exception as error:
        messagebox.showerror("Error", str(error))


tk.Label(
    root,
    text="Select a student and mark attendance",
    font=("Arial", 11)
).pack(pady=5)

buttons = tk.Frame(root)
buttons.pack(pady=10)

tk.Button(
    buttons,
    text="Present",
    bg="green",
    fg="white",
    width=15,
    command=lambda: mark_attendance("Present")
).grid(row=0, column=0, padx=10)

tk.Button(
    buttons,
    text="Absent",
    bg="red",
    fg="white",
    width=15,
    command=lambda: mark_attendance("Absent")
).grid(row=0, column=1, padx=10)

tk.Label(
    root,
    text="Today's Attendance",
    font=("Arial", 14, "bold")
).pack(pady=10)

attendance_table = ttk.Treeview(
    root,
    columns=("Student ID", "Name", "Course", "Status"),
    show="headings",
    height=6
)

for column in ("Student ID", "Name", "Course", "Status"):
    attendance_table.heading(column, text=column)
    attendance_table.column(column, width=150)

attendance_table.pack(fill="x", padx=20)


def load_attendance():
    for item in attendance_table.get_children():
        attendance_table.delete(item)

    records = database.get_attendance(today)

    for record in records:
        attendance_table.insert("", tk.END, values=record)


load_students()
load_attendance()

root.mainloop()
