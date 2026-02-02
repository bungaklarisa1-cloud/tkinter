import tkinter as tk
from tkinter import messagebox
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_login"
)
cursor = db.cursor()

def login():
    user = entry_username.get()
    pw = entry_password.get()
    
    sql = "SELECT * FROM user WHERE username=%s AND password=%s"
    data = (user, pw)
    cursor.execute(sql, data)
    hasil = cursor.fetchone()
    
    if hasil:
        messagebox.showinfo("Login", "Login Berhasil")
    else:
        messagebox.showerror("Login", "Username atau Password salah")
        
root = tk.Tk()
root.title("Login")
root.geometry("300x250")

tk.Label(root, text="Username").pack()
entry_username = tk.Entry(root)
entry_username.pack()

tk.Label(root, text="Password").pack()
entry_password = tk.Entry(root, show="*")
entry_password.pack()

tk.Button(root, text="Login", command=login).pack()

root.mainloop()