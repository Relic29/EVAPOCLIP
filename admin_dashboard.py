import tkinter as tk
from tkinter import ttk
import sqlite3
import csv
import matplotlib.pyplot as plt


def analyze_risk(data, datatype):

    data = str(data)

    if datatype == "Password":

        if len(data) < 6:
            return "Weak Password"

        if data.isdigit():
            return "Brute Force Risk"

        if "123" in data or "password" in data.lower():
            return "Credential Leak"

        return "Password Exposure"

    if datatype == "OTP":
        return "OTP Interception"

    if datatype == "Image":
        return "Possible Data Leak"

    return "Normal"


def export_report():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT username, datatype, data, time FROM paste_logs")

    rows = cursor.fetchall()

    with open("clipboard_security_report.csv","w",newline="",encoding="utf-8") as f:

        writer = csv.writer(f)

        writer.writerow(["User","Type","Data","Time","Risk"])

        for user,typ,data,time in rows:

            risk = analyze_risk(data,typ)

            data = str(data).replace("\n"," ").replace("\r"," ")

            writer.writerow([user,typ,data,time,risk])

    conn.close()

    print("Report exported successfully")


def show_security_graph():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='Text'")
    text = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='Password'")
    password = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='OTP'")
    otp = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='Image'")
    image = cursor.fetchone()[0]

    conn.close()

    labels = ["Text","Password","OTP","Image"]
    values = [text,password,otp,image]

    plt.bar(labels,values)

    plt.title("Clipboard Security Analytics")
    plt.xlabel("Data Type")
    plt.ylabel("Count")

    plt.show()


def open_admin_dashboard():

    root = tk.Tk()
    root.title("Clipboard Security Dashboard")
    root.geometry("950x550")


    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()


    # ---------- LIVE STATS ----------

    cursor.execute("SELECT COUNT(DISTINCT username) FROM paste_logs")
    users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs")
    logs = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='Password'")
    passwords = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM paste_logs WHERE datatype='Image'")
    images = cursor.fetchone()[0]


    stats = f"Users: {users}    |    Clipboard Logs: {logs}    |    Passwords: {passwords}    |    Images: {images}"

    stats_label = tk.Label(root,text=stats,font=("Arial",12,"bold"))
    stats_label.pack(pady=10)


    export_btn = tk.Button(root,text="Export Security Report",command=export_report)
    export_btn.pack(pady=5)

    graph_btn = tk.Button(root,text="Show Security Graph",command=show_security_graph)
    graph_btn.pack(pady=5)


    # ---------- TABLE ----------

    columns = ("User","Type","Data","Time","Risk")

    tree = ttk.Treeview(root,columns=columns,show="headings")

    for col in columns:
        tree.heading(col,text=col)

    tree.pack(fill="both",expand=True)


    tree.tag_configure("danger",background="red")
    tree.tag_configure("warning",background="yellow")


    cursor.execute("SELECT username, datatype, data, time FROM paste_logs")

    rows = cursor.fetchall()


    for user,typ,data,time in rows:

        risk = analyze_risk(data,typ)

        tag = ""

        if risk != "Normal":
            tag = "danger"

        tree.insert("",tk.END,values=(user,typ,data,time,risk),tags=(tag,))


    conn.close()

    root.mainloop()