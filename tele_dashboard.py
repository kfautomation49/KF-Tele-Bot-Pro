import tkinter as tk
from tkinter import messagebox
from tele_database import add_user, get_total_users
from tele_controller import controller


def run_dashboard():
    root = tk.Tk()
    Dashboard(root)
    root.mainloop()


class Dashboard:
    def __init__(self, root):
        self.root = root
        root.title("KF TELE BOT")
        root.geometry("300x200")

        # STATUS
        self.status = tk.Label(root, text="STATUS: OFFLINE", fg="red")
        self.status.pack(pady=10)

        main = tk.Frame(root)
        main.pack(fill="both", expand=True)

        # LEFT USER
        left = tk.Frame(main)
        left.pack(side="left", expand=True)

        self.u = tk.Entry(left)
        self.u.pack()

        self.p = tk.Entry(left, show="*")
        self.p.pack()

        tk.Button(left, text="CREATE USER", command=self.create_user).pack()

        # RIGHT ADMIN
        right = tk.Frame(main)
        right.pack(side="right", expand=True)

        self.au = tk.Entry(right)
        self.au.pack()

        self.ap = tk.Entry(right, show="*")
        self.ap.pack()

        tk.Button(right, text="LOGIN", command=self.login).pack()

        # BOT CONTROL
        tk.Button(root, text="START BOT", bg="green", command=self.start_bot).pack()
        tk.Button(root, text="STOP BOT", bg="red", command=self.stop_bot).pack()

        # AUTO REFRESH
        self.refresh()

    def create_user(self):
        u = self.u.get()
        p = self.p.get()

        if u and p:
            add_user(u, p)
            messagebox.showinfo("OK", "User Created")

    def login(self):
        if self.au.get() == "admin" and self.ap.get() == "admin":
            self.status.config(text="STATUS: ONLINE", fg="blue")

    def start_bot(self):
        controller.start()
        self.status.config(text="STATUS: ONLINE", fg="blue")

    def stop_bot(self):
        controller.stop()
        self.status.config(text="STATUS: OFFLINE", fg="red")

    def refresh(self):
        self.root.after(2000, self.refresh)
