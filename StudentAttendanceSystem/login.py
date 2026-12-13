
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
from pathlib import Path
import database



def login():
    username = username_entry.get()
    password = password_entry.get()

    if database.check_user(username, password):
        messagebox.showinfo("Success", "Login Successful!")

        root.destroy()

        dashboard_path = Path(__file__).resolve().parent / "dashboard.py"
        subprocess.Popen([sys.executable, str(dashboard_path)])

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password!"
        )
database.setup_default_admin()


def open_register():
    register_path = Path(__file__).resolve().parent / "register.py"
    subprocess.Popen([sys.executable, str(register_path)])

root = tk.Tk()
root.title("Student Attendance - Login")
root.geometry("400x500")
root.configure(bg="#111827")
root.resizable(False, False)

tk.Label(
    root,
    text="STUDENT ATTENDANCE",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#111827"
).pack(pady=(35, 10))

tk.Label(
    root,
    text="Login to Your Account",
    font=("Arial", 11),
    fg="#9CA3AF",
    bg="#111827"
).pack(pady=5)

tk.Label(
    root,
    text="Username",
    fg="white",
    bg="#111827"
).pack(pady=(20, 5))

username_entry = tk.Entry(root, font=("Arial", 12))
username_entry.pack()

tk.Label(
    root,
    text="Password",
    fg="white",
    bg="#111827"
).pack(pady=(15, 5))

password_entry = tk.Entry(root, font=("Arial", 12), show="*")
password_entry.pack()


tk.Button(
    root,
    text="LOGIN",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    width=25,
    height=2,
    command=login
).pack(pady=(20, 10))

tk.Button(
    root,
    text="CREATE NEW ACCOUNT",
    font=("Arial", 10, "bold"),
    bg="#374151",
    fg="white",
    width=25,
    height=2,
    command=open_register
).pack(pady=5)

root.mainloop()