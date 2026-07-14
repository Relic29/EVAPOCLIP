import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import matplotlib.pyplot as plt
import os

from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


# ------------------ RISK ------------------
def analyze_risk(data, datatype):

    data = str(data)

    if datatype == "Password":
        if len(data) < 6:
            return "Weak Password"
        if data.isdigit():
            return "Brute Force Risk"
        if "123" in data:
            return "Credential Leak"
        return "Password Exposure"

    if datatype == "Image":
        return "Possible Data Leak"

    return "Normal"


# 🔥 NEW → risk percentage
def calculate_risk_score(data, datatype):

    score = 0

    if datatype == "Password":
        if len(data) < 6:
            score += 40
        if data.isdigit():
            score += 30
        if "123" in data:
            score += 30

    elif datatype == "Image":
        score = 80

    elif datatype == "OTP":
        score = 90

    return score


# ---------------- EXPORT ----------------
def export_report():

    if not os.path.exists("reports"):
        os.makedirs("reports")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT username, datatype, data, time FROM paste_logs")
    rows = cursor.fetchall()
    conn.close()

    styles = getSampleStyleSheet()

    data = [["User", "Type", "Data", "Time", "Risk"]]

    for row in rows:

        d = str(row[2])
        if len(d) > 100:
            d = d[:100] + "..."

        risk = analyze_risk(d, row[1])
        d_para = Paragraph(d, styles["Normal"])

        data.append([row[0], row[1], d_para, row[3], risk])

    pdf = SimpleDocTemplate("reports/report.pdf")

    table = Table(data)
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ]))

    pdf.build([table])

    messagebox.showinfo("Export", "PDF Generated")


# ---------------- GRAPH ----------------
def show_graph():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT datatype, COUNT(*) FROM paste_logs GROUP BY datatype")
    data = cursor.fetchall()
    conn.close()

    labels = [x[0] for x in data]
    values = [x[1] for x in data]

    plt.bar(labels, values)
    plt.title("Analytics")
    plt.show()


# ---------------- RISK DETAILS ----------------
def show_risk_details(tree):

    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Select", "Select a row first")
        return

    values = tree.item(selected[0], "values")

    data = values[2]
    datatype = values[1]

    score = calculate_risk_score(data, datatype)

    if score >= 70:
        suggestion = "⚠ Avoid clipboard for sensitive data"
    elif score >= 40:
        suggestion = "⚠ Use strong passwords"
    else:
        suggestion = "✔ Safe usage"

    messagebox.showinfo(
        "Risk Analysis",
        f"Risk Score: {score}%\n\nSuggestion:\n{suggestion}"
    )


def open_admin_dashboard():

    BG = "#0b1a33"
    CARD = "#1e293b"
    TEXT = "#e2e8f0"
    MUTED = "#94a3b8"
    PRIMARY = "#3b82f6"
    HOVER = "#2563eb"

    root = tk.Tk()
    root.title("Dashboard")
    root.geometry("1100x650")
    root.configure(bg=BG)

    # ---------- TITLE ----------
    tk.Label(root,
             text="🔐 Clipboard Security Dashboard",
             bg=BG, fg=TEXT,
             font=("Segoe UI", 18, "bold")).pack(pady=10)

    tk.Label(root,
             text="Monitor clipboard activity & risks",
             bg=BG, fg=MUTED).pack()

    # ---------- STATS ----------
    stats_frame = tk.Frame(root, bg=BG)
    stats_frame.pack(pady=15)

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM paste_logs")
    logs = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='Password'")
    passwords = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='Image'")
    images = cursor.fetchone()[0]

    conn.close()

    def create_card(title, value, color):
        frame = tk.Frame(stats_frame, bg=CARD, width=140, height=90, bd=0)
        frame.pack(side="left", padx=10)
        frame.pack_propagate(False)

        tk.Label(frame, text=title, bg=CARD, fg=MUTED).pack(pady=5)
        tk.Label(frame, text=value, bg=CARD, fg=color,
                 font=("Segoe UI", 18, "bold")).pack()

    create_card("Logs", logs, "#22c55e")
    create_card("Passwords", passwords, "#eab308")
    create_card("Images", images, "#ef4444")

    # ---------- BUTTON HOVER ----------
    def on_enter(e):
        e.widget["bg"] = HOVER

    def on_leave(e):
        e.widget["bg"] = PRIMARY

    # ---------- BUTTONS ----------
    btn_frame = tk.Frame(root, bg=BG)
    btn_frame.pack(pady=10)

    def create_btn(text, cmd):
        b = tk.Button(btn_frame,
                      text=text,
                      bg=PRIMARY,
                      fg="white",
                      padx=20,
                      pady=8,
                      relief="flat",
                      command=cmd,
                      takefocus=False,
                      cursor="hand2")
        b.pack(side="left", padx=10)
        b.bind("<Enter>", on_enter)
        b.bind("<Leave>", on_leave)

    create_btn("Export Report", export_report)
    create_btn("View Analytics", show_graph)
    create_btn("Analyze Risk", lambda: show_risk_details(tree))

    # ---------- TABLE ----------
    table_frame = tk.Frame(root, bg=BG)
    table_frame.pack(fill="both", expand=True, padx=20, pady=10)

    columns = ("User", "Type", "Data", "Time", "Risk")

    tree = ttk.Treeview(table_frame, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center")

    # Scrollbar
    scroll = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scroll.set)

    tree.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    # ---------- STYLE ----------
    style = ttk.Style()
    style.theme_use("default")

    style.configure("Treeview",
                    background="#020617",
                    foreground="white",
                    rowheight=30,
                    fieldbackground="#020617",
                    bordercolor="#0b1a33",
                    borderwidth=0)

    style.configure("Treeview.Heading",
                    background="#1e293b",
                    foreground="white",
                    font=("Segoe UI", 10, "bold"))

    style.map("Treeview",
              background=[("selected", "#2563eb")])

    tree.tag_configure("danger", background="#7f1d1d")

    # ---------- DATA LOAD ----------
    def refresh():

        for i in tree.get_children():
            tree.delete(i)

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("SELECT username, datatype, data, time FROM paste_logs ORDER BY time DESC")

        for row in cursor.fetchall():

            risk = analyze_risk(row[2], row[1])

            if risk in ["Credential Leak", "Possible Data Leak"]:
                tree.insert("", "end", values=(*row, risk), tags=("danger",))
            else:
                tree.insert("", "end", values=(*row, risk))

        conn.close()

        root.after(3000, refresh)

    refresh()

    # ---------- LOGOUT ----------
    def go_back():
        root.destroy()
        from login import login_screen
        login_screen()

    logout_btn = tk.Button(root,
                           text="Logout",
                           bg="#ef4444",
                           fg="white",
                           relief="flat",
                           padx=15,
                           pady=6,
                           cursor="hand2",
                           command=go_back)
    logout_btn.pack(pady=5)

    logout_btn.bind("<Enter>", lambda e: logout_btn.config(bg="#dc2626"))
    logout_btn.bind("<Leave>", lambda e: logout_btn.config(bg="#ef4444"))

    root.mainloop()