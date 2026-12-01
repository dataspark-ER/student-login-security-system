"""Northstar Student Portal: a polished Tkinter login demo."""

from __future__ import annotations

import csv
import hmac
import os
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


BASE_DIR = Path(__file__).resolve().parent
AUDIT_FILE = BASE_DIR / "login_events.csv"

# Use environment variables to change the demo account without editing the source.
# These defaults are fake demo credentials; do not reuse a real password here.
STUDENT_EMAIL = os.getenv("STUDENT_EMAIL", "student@example.com").strip().lower()
STUDENT_PASSWORD = os.getenv("STUDENT_PASSWORD", "DemoPass!26")
STUDENT_NAME = os.getenv("STUDENT_NAME", "Demo Student")
STUDENT_DEPARTMENT = os.getenv("STUDENT_DEPARTMENT", "Data Science")

INK = "#13233B"
MUTED = "#728097"
NAVY = "#12243D"
TEAL = "#20B99A"
BG = "#F3F6FA"
WHITE = "#FFFFFF"
LINE = "#E5EAF1"


def log_failed_attempt(email: str) -> None:
    """Write a local audit row without saving the entered password."""
    new_file = not AUDIT_FILE.exists()
    with AUDIT_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if new_file:
            writer.writerow(["timestamp", "email_entered", "event"])
        writer.writerow([datetime.now().astimezone().isoformat(timespec="seconds"), email, "login_failed"])


class StudentLoginApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Northstar | Student Portal")
        self.root.geometry("1000x650")
        self.root.minsize(850, 580)
        self.root.configure(bg=BG)
        self.failed_attempts = 0
        self.locked = False
        self.password_visible = False
        self._build_layout()
        self.root.bind("<Return>", lambda _event: self.login())

    def _build_layout(self) -> None:
        self.root.grid_columnconfigure(0, weight=4, minsize=360)
        self.root.grid_columnconfigure(1, weight=6, minsize=490)
        self.root.grid_rowconfigure(0, weight=1)

        hero = tk.Frame(self.root, bg=NAVY)
        hero.grid(row=0, column=0, sticky="nsew")
        hero.grid_columnconfigure(0, weight=1)
        hero.grid_rowconfigure(3, weight=1)

        brand = tk.Frame(hero, bg=NAVY)
        brand.grid(row=0, column=0, sticky="w", padx=42, pady=(36, 0))
        mark = tk.Canvas(brand, width=38, height=38, bg=NAVY, highlightthickness=0)
        mark.pack(side="left")
        mark.create_oval(2, 2, 36, 36, fill="#203B59", outline="")
        mark.create_text(19, 18, text="N", fill="#66E1C7", font=("Segoe UI", 16, "bold"))
        tk.Label(brand, text="NORTHSTAR", bg=NAVY, fg="#F4F7FB",
                 font=("Segoe UI", 11, "bold")).pack(side="left", padx=(10, 0))

        art = tk.Canvas(hero, height=185, bg=NAVY, highlightthickness=0)
        art.grid(row=1, column=0, sticky="ew", padx=30, pady=(46, 8))
        art.create_oval(95, 13, 268, 186, outline="#244766", width=2)
        art.create_oval(125, 43, 238, 156, outline="#2E5A73", width=1)
        art.create_oval(153, 71, 210, 128, fill="#20B99A", outline="")
        art.create_text(181, 100, text="✦", fill="#10243B", font=("Segoe UI", 22, "bold"))
        art.create_line(82, 100, 124, 100, fill="#4B6983", width=2)
        art.create_line(239, 100, 282, 100, fill="#4B6983", width=2)
        art.create_oval(77, 95, 87, 105, fill="#EFBA6B", outline="")
        art.create_oval(278, 95, 288, 105, fill="#7C9CF5", outline="")
        for x, y in [(55, 44), (293, 54), (82, 157), (280, 150), (181, 25)]:
            art.create_oval(x, y, x + 4, y + 4, fill="#A7BBD0", outline="")

        tk.Label(hero, text="Your next chapter\nstarts here.", bg=NAVY, fg=WHITE,
                 font=("Segoe UI", 28, "bold"), justify="left", anchor="w").grid(
                     row=2, column=0, sticky="ew", padx=42, pady=(12, 8))
        tk.Label(hero, text="A simple, secure space for students to sign in\nand get back to learning.",
                 bg=NAVY, fg="#B7C6D8", font=("Segoe UI", 11), justify="left",
                 anchor="w").grid(row=3, column=0, sticky="new", padx=42)
        footer = tk.Frame(hero, bg=NAVY)
        footer.grid(row=4, column=0, sticky="ew", padx=42, pady=(0, 30))
        tk.Label(footer, text="●", bg=NAVY, fg=TEAL, font=("Segoe UI", 10)).pack(side="left")
        tk.Label(footer, text="  STUDENT PORTAL  ·  DATA SCIENCE", bg=NAVY,
                 fg="#A8B9CC", font=("Segoe UI", 9, "bold")).pack(side="left")

        panel = tk.Frame(self.root, bg=BG)
        panel.grid(row=0, column=1, sticky="nsew")
        panel.grid_rowconfigure(0, weight=1)
        panel.grid_columnconfigure(0, weight=1)
        card = tk.Frame(panel, bg=WHITE, highlightbackground=LINE, highlightthickness=1)
        card.grid(row=0, column=0, sticky="nsew", padx=44, pady=50)
        card.grid_columnconfigure(0, weight=1)

        content = tk.Frame(card, bg=WHITE)
        content.grid(row=0, column=0, sticky="ew", padx=44, pady=(45, 35))
        content.grid_columnconfigure(0, weight=1)
        tk.Label(content, text="WELCOME BACK", bg=WHITE, fg=TEAL,
                 font=("Segoe UI", 9, "bold")).grid(row=0, column=0, sticky="w")
        tk.Label(content, text="Sign in to your account", bg=WHITE, fg=INK,
                 font=("Segoe UI", 22, "bold")).grid(row=1, column=0, sticky="w", pady=(8, 4))
        tk.Label(content, text="Enter your student details to continue.", bg=WHITE, fg=MUTED,
                 font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w", pady=(0, 28))

        tk.Label(content, text="EMAIL ADDRESS", bg=WHITE, fg="#34445C",
                 font=("Segoe UI", 9, "bold")).grid(row=3, column=0, sticky="w", pady=(0, 7))
        self.email_entry = tk.Entry(content, font=("Segoe UI", 11), bg="#F9FBFD", fg=INK,
                                    insertbackground=TEAL, relief="flat", highlightthickness=1,
                                    highlightbackground=LINE, highlightcolor=TEAL)
        self.email_entry.grid(row=4, column=0, sticky="ew", ipady=12, padx=1)
        self.email_entry.insert(0, "")

        tk.Label(content, text="PASSWORD", bg=WHITE, fg="#34445C",
                 font=("Segoe UI", 9, "bold")).grid(row=5, column=0, sticky="w", pady=(20, 7))
        password_row = tk.Frame(content, bg="#F9FBFD", highlightthickness=1,
                                highlightbackground=LINE, highlightcolor=TEAL)
        password_row.grid(row=6, column=0, sticky="ew")
        password_row.grid_columnconfigure(0, weight=1)
        self.password_entry = tk.Entry(password_row, font=("Segoe UI", 11), bg="#F9FBFD", fg=INK,
                                       insertbackground=TEAL, relief="flat", show="•")
        self.password_entry.grid(row=0, column=0, sticky="ew", ipady=12, padx=(12, 4))
        self.toggle_button = tk.Button(password_row, text="Show", command=self.toggle_password,
                                       bg="#F9FBFD", fg="#58708A", activebackground="#F9FBFD",
                                       activeforeground=TEAL, relief="flat", bd=0,
                                       font=("Segoe UI", 9, "bold"), cursor="hand2")
        self.toggle_button.grid(row=0, column=1, padx=(4, 10))

        self.status_label = tk.Label(content, text="", bg=WHITE, fg="#D25662",
                                     font=("Segoe UI", 9), anchor="w")
        self.status_label.grid(row=7, column=0, sticky="ew", pady=(10, 0))
        self.login_button = tk.Button(content, text="Sign in  →", command=self.login,
                                      bg=TEAL, fg=WHITE, activebackground="#189E86",
                                      activeforeground=WHITE, relief="flat", bd=0,
                                      font=("Segoe UI", 11, "bold"), cursor="hand2")
        self.login_button.grid(row=8, column=0, sticky="ew", pady=(18, 13), ipady=12)
        tk.Label(content, text="Protected demo · Failed sign-ins are logged locally without passwords.",
                 bg=WHITE, fg="#8794A6", font=("Segoe UI", 8), wraplength=380,
                 justify="left").grid(row=9, column=0, sticky="w", pady=(4, 0))

        self.email_entry.focus_set()

    def toggle_password(self) -> None:
        self.password_visible = not self.password_visible
        self.password_entry.configure(show="" if self.password_visible else "•")
        self.toggle_button.configure(text="Hide" if self.password_visible else "Show")

    def login(self) -> None:
        if self.locked:
            return
        entered_email = self.email_entry.get().strip().lower()
        entered_password = self.password_entry.get()
        email_ok = hmac.compare_digest(entered_email.encode(), STUDENT_EMAIL.encode())
        password_ok = hmac.compare_digest(entered_password.encode(), STUDENT_PASSWORD.encode())
        if email_ok and password_ok:
            self.status_label.configure(text="Signed in successfully.", fg="#178B73")
            self.failed_attempts = 0
            self.password_entry.delete(0, tk.END)
            self.password_visible = False
            self.password_entry.configure(show="•")
            self.toggle_button.configure(text="Show")
            messagebox.showinfo("Welcome", f"Welcome back, {STUDENT_NAME}!\n{STUDENT_DEPARTMENT}")
            return

        self.failed_attempts += 1
        log_failed_attempt(entered_email)
        self.password_entry.delete(0, tk.END)
        remaining = 5 - self.failed_attempts
        if remaining > 0:
            self.status_label.configure(
                text=f"Email or password is incorrect. {remaining} attempt(s) remaining.", fg="#D25662")
            return
        self.locked = True
        self.login_button.configure(state="disabled", bg="#A9B3C0", cursor="arrow")
        self.status_label.configure(text="Too many attempts. Sign-in is paused for 30 seconds.", fg="#D25662")
        self.root.after(30_000, self._unlock)

    def _unlock(self) -> None:
        self.failed_attempts = 0
        self.locked = False
        self.login_button.configure(state="normal", bg=TEAL, cursor="hand2")
        self.status_label.configure(text="You can try signing in again.", fg=MUTED)


def main() -> None:
    root = tk.Tk()
    StudentLoginApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
