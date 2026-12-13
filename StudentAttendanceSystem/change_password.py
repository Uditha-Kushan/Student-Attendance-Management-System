
import tkinter as tk
from tkinter import messagebox
import database


def update_password():
    username = username_entry.get().strip()
    old_password = old_entry.get()
    new_password = new_entry.get()
    confirm_password = confirm_entry.get()

    if not username or not old_password or not new_password or not confirm_password:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    if new_password != confirm_password:
        messagebox.showerror("Error", "New passwords do not match!")
        return

    if len(new_password) < 4:
        messagebox.showwarning(
            "Warning",
            "Password must contain at least 4 characters!"
        )
        return

    success = database.change_password(
        username, old_password, new_password
    )

    if success:
        messagebox.showinfo(
            "Success",
            "Password changed successfully!"
        )
        root.destroy()
    else:
        messagebox.showerror(
            "Error",
            "Username or old password is incorrect!"
        )


root = tk.Tk()
root.title("Change Password")
root.geometry("420x480")
root.configure(bg="#111827")
root.resizable(False, False)

tk.Label(
    root,
    text="CHANGE PASSWORD",
    font=("Arial", 19, "bold"),
    fg="white",
    bg="#111827"
).pack(pady=25)


def create_field(title, show=None):
    tk.Label(
        root,
        text=title,
        fg="white",
        bg="#111827"
    ).pack(pady=(10, 5))

    entry = tk.Entry(root, font=("Arial", 12), show=show)
    entry.pack()
    return entry


username_entry = create_field("Username")
old_entry = create_field("Old Password", "*")
new_entry = create_field("New Password", "*")
confirm_entry = create_field("Confirm New Password", "*")

tk.Button(
    root,
    text="UPDATE PASSWORD",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    width=22,
    command=update_password
).pack(pady=30)

root.mainloop()
