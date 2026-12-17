"""Employee database manager: SQLite create/read/update/delete with a Tkinter window.

Run with: python3 employee_manager.py
All queries are parameterized to prevent SQL injection.
"""
import sqlite3
import tkinter as tk
from tkinter import messagebox

DB = "mydatabase.db"


def run(sql, params=()):
    """Run one statement and return any rows."""
    conn = sqlite3.connect(DB)
    with conn:
        rows = conn.execute(sql, params).fetchall()
    conn.close()
    return rows


def create_database():
    run("""CREATE TABLE IF NOT EXISTS employees (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               salary REAL NOT NULL)""")


def insert_employee(name, salary):
    run("INSERT INTO employees (name, salary) VALUES (?, ?)", (name, salary))


def get_all_employees():
    return run("SELECT * FROM employees")


def get_employee_by_id(emp_id):
    rows = run("SELECT * FROM employees WHERE id = ?", (emp_id,))
    return rows[0] if rows else None


def get_employees_by_min_salary(min_salary):
    return run("SELECT * FROM employees WHERE salary > ?", (min_salary,))


def update_salary(emp_id, new_salary):
    run("UPDATE employees SET salary = ? WHERE id = ?", (new_salary, emp_id))


def delete_employee(emp_id):
    run("DELETE FROM employees WHERE id = ?", (emp_id,))


def run_gui():
    create_database()
    root = tk.Tk()
    root.title("Employee Manager")

    output = tk.Text(root, width=60, height=15)
    output.pack(padx=10, pady=5)

    frame = tk.Frame(root)
    frame.pack(padx=10, pady=5)
    entries = {}
    for column, (label, width) in enumerate([("Name", 20), ("Salary", 10), ("ID", 5)]):
        tk.Label(frame, text=label + ":").grid(row=0, column=column * 2)
        entries[label] = tk.Entry(frame, width=width)
        entries[label].grid(row=0, column=column * 2 + 1)

    def show(text):
        output.delete("1.0", tk.END)
        output.insert(tk.END, text)

    def show_rows(rows):
        if not rows:
            show("No employees found.")
            return
        lines = [f"{'ID':<6}{'Name':<25}{'Salary':>12}", "-" * 43]
        lines += [f"{r[0]:<6}{r[1]:<25}{'$' + format(r[2], ',.2f'):>12}" for r in rows]
        show("\n".join(lines))

    def number(label, kind):
        try:
            return kind(entries[label].get().strip())
        except ValueError:
            messagebox.showwarning("Error", f"Enter a valid {label}.")
            return None

    def on_add():
        name, salary = entries["Name"].get().strip(), number("Salary", float)
        if salary is None:
            return
        if not name:
            messagebox.showwarning("Error", "Enter a name.")
            return
        insert_employee(name, salary)
        show(f"Added: {name}, ${salary:,.2f}")

    def on_search_id():
        emp_id = number("ID", int)
        if emp_id is not None:
            row = get_employee_by_id(emp_id)
            show_rows([row] if row else [])

    def on_search_salary():
        minimum = number("Salary", float)
        if minimum is not None:
            show_rows(get_employees_by_min_salary(minimum))

    def on_update():
        emp_id, salary = number("ID", int), number("Salary", float)
        if emp_id is None or salary is None:
            return
        update_salary(emp_id, salary)
        show_rows(get_all_employees())

    def on_delete():
        emp_id = number("ID", int)
        if emp_id is not None:
            delete_employee(emp_id)
            show_rows(get_all_employees())

    buttons = tk.Frame(root)
    buttons.pack(padx=10, pady=5)
    commands = [("Add Employee", on_add), ("View All", lambda: show_rows(get_all_employees())),
                ("Search by ID", on_search_id), ("Salary > X", on_search_salary),
                ("Update Salary", on_update), ("Delete", on_delete), ("Exit", root.destroy)]
    for i, (label, command) in enumerate(commands):
        tk.Button(buttons, text=label, command=command).grid(row=i // 4, column=i % 4, padx=3, pady=3)

    root.mainloop()


if __name__ == "__main__":
    run_gui()
