import tkinter as tk
from tkinter import messagebox
import sqlite3

from admin_dashboard import open_admin_dashboard
from user_clipboard import start_user_clipboard
from cyber_theme import cyber_background


def login_screen():

    root = tk.Tk()
    root.title("Clipboard Security Login")
    root.geometry("500x400")
    root.configure(bg="white")

    canvas = cyber_background(root)

    title = tk.Label(
        root,
        text="Clipboard Monitor Login",
        font=("Arial",18,"bold"),
        bg="white",
        fg="black"
    )

    title.pack(pady=30)

    tk.Label(root,text="Username",bg="white",fg="black").pack()

    entry_user = tk.Entry(root,width=30)
    entry_user.pack(pady=5)

    tk.Label(root,text="Password",bg="white",fg="black").pack()

    entry_pass = tk.Entry(root,show="*",width=30)
    entry_pass.pack(pady=5)

    def login():

        username = entry_user.get()
        password = entry_pass.get()

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT role FROM users WHERE username=? AND password=?",
            (username,password)
        )

        result = cursor.fetchone()

        if result:

            role = result[0]

            cursor.execute(
                "INSERT INTO login_logs(username) VALUES(?)",
                (username,)
            )

            conn.commit()
            conn.close()

            root.destroy()

            if role == "admin":
                open_admin_dashboard()
            else:
                start_user_clipboard(username)

        else:

            conn.close()
            messagebox.showerror("Error","Invalid Login")

    login_btn = tk.Button(
        root,
        text="Login",
        command=login,
        bg="#2563eb",
        fg="white",
        width=20
    )

    login_btn.pack(pady=20)

    root.mainloop()