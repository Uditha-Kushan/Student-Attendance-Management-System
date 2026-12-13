
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
from datetime import date
from openpyxl import Workbook
import database

database.create_table()
database.create_attendance_table()

root = tk.Tk()
root.title("Attendance Reports")
root.geometry("900x550")
root.configure(bg="#F3F4F6")

tk.Label(
    root,
    text="Student Attendance Reports",
    font=("Arial", 20, "bold"),
    bg="#F3F4F6"
).pack(pady=15)

# Date Filter Frame
filter_frame = tk.Frame(root, bg="#F3F4F6")
filter_frame.pack(pady=10)

tk.Label(
    filter_frame,
    text="Select Date (YYYY-MM-DD):",
    font=("Arial", 11),
    bg="#F3F4F6"
).pack(side="left", padx=5)

date_entry = tk.Entry(
    filter_frame,
    font=("Arial", 11),
    width=15
)
date_entry.pack(side="left", padx=5)

date_entry.insert(0, date.today().isoformat())


def load_report():
    selected_date = date_entry.get().strip()

    try:
        date.fromisoformat(selected_date)
    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Please enter date as YYYY-MM-DD"
        )
        return

    for item in table.get_children():
        table.delete(item)

    records = database.get_attendance_summary_by_date(
        selected_date
    )

    for record in records:
        table.insert("", tk.END, values=record)


def show_today():
    date_entry.delete(0, tk.END)
    date_entry.insert(0, date.today().isoformat())
    load_report()


def export_to_excel():
    selected_date = date_entry.get().strip()

    try:
        date.fromisoformat(selected_date)
    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Please enter date as YYYY-MM-DD"
        )
        return

    records = database.get_attendance_summary_by_date(
        selected_date
    )

    if not records or not any(record[5] > 0 for record in records):
        messagebox.showwarning(
            "No Data",
            "No attendance records for this date!"
        )
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel Files", "*.xlsx")],
        title="Save Attendance Report"
    )

    if not file_path:
        return

    try:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Attendance Report"

        sheet.append([
            "Student ID",
            "Name",
            "Course",
            "Present",
            "Absent",
            "Total"
        ])

        for record in records:
            sheet.append(list(record))

        for column in sheet.columns:
            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            sheet.column_dimensions[column_letter].width = max_length + 5

        workbook.save(file_path)

        messagebox.showinfo(
            "Success",
            "Attendance Report exported successfully!"
        )

    except Exception as error:
        messagebox.showerror("Export Error", str(error))


# Filter Buttons
tk.Button(
    filter_frame,
    text="Filter Report",
    command=load_report,
    bg="#2563EB",
    fg="white",
    width=13
).pack(side="left", padx=5)

tk.Button(
    filter_frame,
    text="Today",
    command=show_today,
    bg="#64748B",
    fg="white",
    width=10
).pack(side="left", padx=5)

# Report Table
table = ttk.Treeview(
    root,
    columns=(
        "Student ID",
        "Name",
        "Course",
        "Present",
        "Absent",
        "Total"
    ),
    show="headings"
)

for column in (
    "Student ID", "Name", "Course",
    "Present", "Absent", "Total"
):
    table.heading(column, text=column)
    table.column(column, width=135)

table.pack(fill="both", expand=True, padx=20, pady=15)

# Export Button
tk.Button(
    root,
    text="Export to Excel",
    command=export_to_excel,
    width=20,
    bg="#16A34A",
    fg="white"
).pack(pady=10)

load_report()

root.mainloop()
