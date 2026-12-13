
import tkinter as tk
from tkinter import messagebox
import database


def register_user():
    username = username_entry.get().strip()
    password = password_entry.get()
    confirm_password = confirm_entry.get()

    if not username or not password or not confirm_password:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    if password != confirm_password:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    if len(password) < 4:
        messagebox.showwarning(
            "Warning",
            "Password must contain at least 4 characters!"
        )
        return

    success = database.add_user(username, password)

    if success:
        messagebox.showinfo(
            "Success",
            "New user registered successfully!"
        )
        root.destroy()
    else:
        messagebox.showerror(
            "Error",
            "This username already exists!"
        )


root = tk.Tk()
root.title("Register New User")
root.geometry("400x420")
root.configure(bg="#111827")
root.resizable(False, False)

tk.Label(
    root,
    text="CREATE ACCOUNT",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#111827"
).pack(pady=(30, 20))

tk.Label(root, text="Username", fg="white",
         bg="#111827").pack(pady=5)

username_entry = tk.Entry(root, font=("Arial", 12))
username_entry.pack()

tk.Label(root, text="Password", fg="white",
         bg="#111827").pack(pady=10)

password_entry = tk.Entry(root, font=("Arial", 12), show="*")
password_entry.pack()

tk.Label(root, text="Confirm Password", fg="white",
         bg="#111827").pack(pady=10)

confirm_entry = tk.Entry(root, font=("Arial", 12), show="*")
confirm_entry.pack()

tk.Button(
    root,
    text="REGISTER",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    width=20,
    command=register_user
).pack(pady=30)

root.mainloop()
