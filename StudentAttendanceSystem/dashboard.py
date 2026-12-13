
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent

root = tk.Tk()
root.title("Student Attendance Management System")
root.geometry("950x650")
root.configure(bg="#111827")
root.resizable(True, True)


def open_window(filename):
    file_path = BASE_DIR / filename

    if not file_path.exists():
        messagebox.showerror(
            "Error",
            f"{filename} file not found!"
        )
        return

    try:
        subprocess.Popen(
            [sys.executable, str(file_path)],
            cwd=str(BASE_DIR)
        )
    except Exception as error:
        messagebox.showerror("Error", str(error))


# Header
header = tk.Frame(root, bg="#111827")
header.pack(fill="x", padx=40, pady=30)

tk.Label(
    header,
    text="STUDENT ATTENDANCE",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#111827"
).pack(anchor="w")

tk.Label(
    header,
    text="Management System Dashboard",
    font=("Arial", 12),
    fg="#9CA3AF",
    bg="#111827"
).pack(anchor="w", pady=5)


# Welcome Section
welcome = tk.Frame(root, bg="#1F2937")
welcome.pack(fill="x", padx=40, pady=15)

tk.Label(
    welcome,
    text="Welcome Back!",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#1F2937"
).pack(anchor="w", padx=25, pady=(20, 5))

tk.Label(
    welcome,
    text="Manage your students and attendance records.",
    font=("Arial", 11),
    fg="#D1D5DB",
    bg="#1F2937"
).pack(anchor="w", padx=25, pady=(0, 20))


# Statistics Section
import database

stats_frame = tk.Frame(root, bg="#111827")
stats_frame.pack(fill="x", padx=40, pady=10)

stat_labels = []

def refresh_stats():
    total, present, absent, percentage = database.get_dashboard_stats()

    values = [
        total,
        present,
        absent,
        f"{percentage:.1f}%"
    ]

    for label, value in zip(stat_labels, values):
        label.config(text=str(value))


stat_titles = [
    ("Total Students", "#60A5FA"),
    ("Today's Present", "#34D399"),
    ("Today's Absent", "#F87171"),
    ("Attendance Rate", "#C4B5FD")
]

for i, (title, color) in enumerate(stat_titles):
    box = tk.Frame(stats_frame, bg="#1F2937", width=195, height=100)
    box.grid(row=0, column=i, padx=5, sticky="nsew")
    box.pack_propagate(False)

    tk.Label(
        box,
        text=title,
        fg="#D1D5DB",
        bg="#1F2937",
        font=("Arial", 10)
    ).pack(pady=(15, 5))

    value_label = tk.Label(
        box,
        text="0",
        fg=color,
        bg="#1F2937",
        font=("Arial", 20, "bold")
    )
    value_label.pack()

    stat_labels.append(value_label)

refresh_stats()


def logout():
    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if answer:
        root.destroy()

        login_path = BASE_DIR / "login.py"
        subprocess.Popen([sys.executable, str(login_path)])
def open_change_password():
    password_path = BASE_DIR / "change_password.py"
    subprocess.Popen([sys.executable, str(password_path)])

# Logout Button
logout_frame = tk.Frame(root, bg="#111827")
logout_frame.pack(fill="x", padx=40, pady=5)

tk.Button(
    logout_frame,
    text="LOGOUT",
    font=("Arial", 10, "bold"),
    bg="#DC2626",
    fg="white",
    width=15,
    command=logout
).pack(side="right")
tk.Button(
    logout_frame,
    text="CHANGE PASSWORD",
    font=("Arial", 10, "bold"),
    bg="#2563EB",
    fg="white",
    width=18,
    command=open_change_password
).pack(side="right", padx=10)

# Dashboard Cards
cards = tk.Frame(root, bg="#111827")
cards.pack(fill="both", expand=True, padx=40, pady=20)


def logout():
    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if answer:
        root.destroy()

        login_path = BASE_DIR / "login.py"
        subprocess.Popen([sys.executable, str(login_path)])

def create_card(parent, title, description,
                color, filename, icon):

    card = tk.Frame(
        parent,
        bg="#1F2937",
        width=250,
        height=220
    )

    card.pack_propagate(False)

    tk.Label(
        card,
        text=icon,
        font=("Arial", 30),
        bg="#1F2937",
        fg=color
    ).pack(pady=(20, 5))

    tk.Label(
        card,
        text=title,
        font=("Arial", 16, "bold"),
        bg="#1F2937",
        fg="white"
    ).pack()

    tk.Label(
        card,
        text=description,
        font=("Arial", 10),
        bg="#1F2937",
        fg="#9CA3AF"
    ).pack(pady=8)

    tk.Button(
        card,
        text="Open",
        font=("Arial", 11, "bold"),
        bg=color,
        fg="white",
        activebackground=color,
        activeforeground="white",
        relief="flat",
        width=18,
        cursor="hand2",
        command=lambda: open_window(filename)
    ).pack(pady=10)


    # Make entire card clickable
   
    # Make entire card clickable + hover effect
    def make_clickable(widget):

        widget.configure(cursor="hand2")

        # Click event
        if not isinstance(widget, tk.Button):
            widget.bind(
                "<Button-1>",
                lambda event: open_window(filename)
            )

        # Hover effect
        widget.bind(
            "<Enter>",
            lambda event: card.configure(
                highlightbackground=color,
                highlightthickness=2
            )
        )

        widget.bind(
            "<Leave>",
            lambda event: card.configure(
                highlightbackground="#374151",
                highlightthickness=1
            )
        )

        for child in widget.winfo_children():
            make_clickable(child)

    make_clickable(card)

    return card


   


student_card = create_card(
    cards,
    "Student Management",
    "Register and manage students",
    "#2563EB",
    "main.py",
    "👨‍🎓"
)

student_card.grid(row=0, column=0, padx=10, pady=15)

attendance_card = create_card(
    cards,
    "Attendance",
    "Mark Present or Absent",
    "#059669",
    "attendance_window.py",
    "📅"
)

attendance_card.grid(row=0, column=1, padx=10, pady=15)

report_card = create_card(
    cards,
    "Attendance Reports",
    "View student attendance",
    "#7C3AED",
    "report_window.py",
    "📊"
)

report_card.grid(row=0, column=2, padx=10, pady=15)


# Footer
tk.Label(
    root,
    text="Student Attendance Management System | Python + SQLite",
    font=("Arial", 10),
    fg="#6B7280",
    bg="#111827"
).pack(pady=15)


root.mainloop()
