import tkinter as tk
from tkinter import messagebox
import sqlite3

from admin_dashboard import open_admin_dashboard
from user_clipboard import start_user_clipboard

BG = "#0f172a"
CARD = "#1e293b"
TEXT = "#e2e8f0"
PRIMARY = "#2563eb"


def login_screen():

    def login():

        username = entry_user.get()
        password = entry_pass.get()
        selected_role = role_var.get()

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT role FROM users WHERE username=? AND password=?",
            (username, password)
        )

        result = cursor.fetchone()
        conn.close()

        if result and result[0] == selected_role:

            root.destroy()

            if selected_role == "admin":
                open_admin_dashboard()
            else:
                start_user_clipboard(username)

        else:
            messagebox.showerror("Error", "Invalid Login")

    root = tk.Tk()
    root.title("Login")
    root.geometry("400x320")
    root.configure(bg=BG)

    frame = tk.Frame(root, bg=CARD, padx=20, pady=20)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="Secure Clipboard Monitor",
             fg=TEXT, bg=CARD).pack(pady=10)

    entry_user = tk.Entry(frame)
    entry_user.pack(pady=5)

    entry_pass = tk.Entry(frame, show="*")
    entry_pass.pack(pady=5)

    # 🔥 ROLE SELECT
    role_var = tk.StringVar(value="user")
    tk.OptionMenu(frame, role_var, "admin", "user").pack(pady=5)

    tk.Button(frame, text="Login",
              bg=PRIMARY, fg="white",
              command=login).pack(pady=10)

    root.mainloop()