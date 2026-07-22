import tkinter as tk
from tkinter import messagebox
import random
import string


def generate_password():
    username = entry_name.get().strip()

    if username == "":
        messagebox.showwarning("Input Required", "Please enter your name.")
        return

    letters = string.ascii_letters
    digits = string.digits
    symbols = "!@#$%^&*()-_=+[]{}<>?/"

    # Ensure password contains all required character types
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(digits),
        random.choice(symbols),
    ]

    # Add random characters
    all_characters = letters + digits + symbols
    while len(password) < 12:
        password.append(random.choice(all_characters))

    random.shuffle(password)

    # Add first 3 letters of username as a personalized prefix
    final_password = username[:3].capitalize() + "".join(password)

    password_var.set(final_password)


def copy_password():
    password = password_var.get()

    if password == "":
        messagebox.showwarning("No Password", "Generate a password first.")
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo("Copied", "Password copied to clipboard.")


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Strong Password Generator")
root.geometry("500x320")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Strong Password Generator",
    font=("Arial", 18, "bold"),
)
title.pack(pady=15)

name_label = tk.Label(root, text="Enter Your Name:", font=("Arial", 11))
name_label.pack()

entry_name = tk.Entry(root, width=35, font=("Arial", 12))
entry_name.pack(pady=5)

generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 11, "bold"),
    width=20,
    command=generate_password,
)
generate_btn.pack(pady=15)

password_var = tk.StringVar()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Courier New", 14, "bold"),
    width=30,
    justify="center",
)
password_entry.pack(pady=10)

copy_btn = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 11),
    width=15,
    command=copy_password,
)
copy_btn.pack(pady=10)

root.mainloop()