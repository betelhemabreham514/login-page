from tkinter import *
from tkinter import messagebox

# Login Function
def login():
    username = entry_username.get()
    password = entry_password.get()

    if username == "admin" and password == "1234":
        messagebox.showinfo("Login", "Login Successful!")
    else:
        messagebox.showerror("Login", "Invalid Username or Password")

# Main Window
root = Tk()
root.title("Login Page")
root.geometry("350x250")

# Title
title = Label(root, text="LOGIN FORM", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Username
label_username = Label(root, text="Username")
label_username.pack()

entry_username = Entry(root, width=30)
entry_username.pack(pady=5)

# Password
label_password = Label(root, text="Password")
label_password.pack()

entry_password = Entry(root, width=30, show="*")
entry_password.pack(pady=5)

# Login Button
btn_login = Button(root, text="Login", command=login, width=15)
btn_login.pack(pady=15)

# Run Window
root.mainloop()
