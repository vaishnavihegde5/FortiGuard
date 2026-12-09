"""FortiGuard - a small three-level authentication demo."""

import hashlib
import secrets
import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

DB_PATH = Path(__file__).with_name("fortiguard.db")


def digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def database() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.execute(
        """CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY, password TEXT NOT NULL,
        question TEXT NOT NULL, answer TEXT NOT NULL)"""
    )
    return connection


class FortiGuard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("FortiGuard Authentication")
        self.geometry("430x360")
        self.resizable(False, False)
        self.user = ""
        self.otp = ""
        self.show_register()

    def page(self, title: str):
        for widget in self.winfo_children():
            widget.destroy()
        frame = ttk.Frame(self, padding=30)
        frame.pack(expand=True)
        ttk.Label(frame, text="FortiGuard", font=("Segoe UI", 20, "bold")).grid(columnspan=2, pady=(0, 4))
        ttk.Label(frame, text=title).grid(columnspan=2, pady=(0, 18))
        return frame

    @staticmethod
    def field(frame, row, label, secret=False, choices=None):
        ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", padx=(0, 12), pady=5)
        entry = ttk.Combobox(frame, width=25, state="readonly", values=choices) if choices else ttk.Entry(frame, width=28, show="•" if secret else "")
        entry.grid(row=row, column=1, pady=5)
        return entry

    def show_register(self):
        frame = self.page("Create an account")
        username = self.field(frame, 2, "New Username")
        password = self.field(frame, 3, "New Password", True)
        question = self.field(frame, 4, "Security Question", choices=(
            "What is your favorite sport?", "What is your favorite color?",
            "What is the name of your first school?"))
        answer = self.field(frame, 5, "Answer", True)
        ttk.Button(frame, text="Register", command=lambda: self.register(
            username.get(), password.get(), question.get(), answer.get())).grid(row=6, column=1, sticky="e", pady=(15, 0))
        ttk.Button(frame, text="Already registered? Sign in", command=self.show_login).grid(row=7, columnspan=2, pady=(12, 0))
        username.focus()

    def register(self, username, password, question, answer):
        if not all((username, password, question, answer)):
            return messagebox.showerror("Missing details", "Complete every field.")
        try:
            with database() as db:
                db.execute("INSERT INTO users VALUES (?, ?, ?, ?)",
                           (username, digest(password), question, digest(answer.casefold())))
        except sqlite3.IntegrityError:
            return messagebox.showerror("Unavailable", "That username is already registered.")
        messagebox.showinfo("Registered", "User registered successfully.")
        self.show_login()

    def show_login(self):
        frame = self.page("Level 1 of 3 - Password")
        username = self.field(frame, 2, "Username")
        password = self.field(frame, 3, "Password", True)
        ttk.Button(frame, text="Continue", command=lambda: self.check_password(
            username.get(), password.get())).grid(row=4, column=1, sticky="e", pady=(15, 0))
        ttk.Button(frame, text="Create account", command=self.show_register).grid(row=5, columnspan=2, pady=(12, 0))
        username.focus()

    def check_password(self, username, password):
        with database() as db:
            user = db.execute("SELECT username FROM users WHERE username=? AND password=?", (username, digest(password))).fetchone()
        if not user:
            return messagebox.showerror("Access denied", "Incorrect username or password.")
        self.user, self.otp = username, f"{secrets.randbelow(1_000_000):06}"
        self.show_otp()

    def show_otp(self):
        frame = self.page("Level 2 of 3 - One-time code")
        ttk.Label(frame, text=f"Demo OTP: {self.otp}", foreground="#176b3a").grid(columnspan=2, pady=(0, 12))
        code = self.field(frame, 3, "Enter OTP")
        ttk.Button(frame, text="Verify", command=lambda: self.check_otp(code.get())).grid(row=4, column=1, sticky="e", pady=(15, 0))
        code.focus()

    def check_otp(self, code):
        if secrets.compare_digest(code, self.otp):
            self.show_question()
        else:
            messagebox.showerror("Access denied", "The OTP is incorrect.")

    def show_question(self):
        with database() as db:
            question = db.execute("SELECT question FROM users WHERE username=?", (self.user,)).fetchone()[0]
        frame = self.page("Level 3 of 3 - Security question")
        ttk.Label(frame, text=question, wraplength=310).grid(columnspan=2, pady=(0, 12))
        answer = self.field(frame, 3, "Answer", True)
        ttk.Button(frame, text="Unlock", command=lambda: self.check_answer(answer.get())).grid(row=4, column=1, sticky="e", pady=(15, 0))
        answer.focus()

    def check_answer(self, answer):
        with database() as db:
            expected = db.execute("SELECT answer FROM users WHERE username=?", (self.user,)).fetchone()[0]
        if secrets.compare_digest(digest(answer.casefold()), expected):
            messagebox.showinfo("FortiGuard", f"Access granted. Welcome, {self.user}!")
            self.show_login()
        else:
            messagebox.showerror("Access denied", "The security answer is incorrect.")


if __name__ == "__main__":
    FortiGuard().mainloop()
