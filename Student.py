import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

# ------------------- Database Setup --------------------
def connect_db():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            grade TEXT
        )
    ''')
    conn.commit()
    conn.close()

# ------------------- Database Functions --------------------
def insert_student(name, age, grade):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
    conn.commit()
    conn.close()
    view_students()

def view_students():
    for row in tree.get_children():
        tree.delete(row)
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", tk.END, values=row)
    conn.close()

def search_student(name):
    for row in tree.get_children():
        tree.delete(row)
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", tk.END, values=row)
    conn.close()

def update_student(student_id, name, age, grade):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET name = ?, age = ?, grade = ? WHERE id = ?", (name, age, grade, student_id))
    conn.commit()
    conn.close()
    view_students()

def delete_student(student_id):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    view_students()

# ------------------- GUI Setup --------------------
def on_add():
    name = name_entry.get()
    age = age_entry.get()
    grade = grade_entry.get()
    if not name or not age or not grade:
        messagebox.showwarning("Input Error", "All fields are required.")
        return
    insert_student(name, age, grade)
    clear_fields()

def on_update():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Select student", "Please select a student to update.")
        return
    values = tree.item(selected, 'values')
    student_id = values[0]
    update_student(student_id, name_entry.get(), age_entry.get(), grade_entry.get())
    clear_fields()

def on_delete():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Select student", "Please select a student to delete.")
        return
    values = tree.item(selected, 'values')
    delete_student(values[0])
    clear_fields()

def on_search():
    search_student(search_entry.get())

def on_select(event):
    selected = tree.focus()
    if selected:
        values = tree.item(selected, 'values')
        name_entry.delete(0, tk.END)
        name_entry.insert(0, values[1])
        age_entry.delete(0, tk.END)
        age_entry.insert(0, values[2])
        grade_entry.delete(0, tk.END)
        grade_entry.insert(0, values[3])

def clear_fields():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)
    search_entry.delete(0, tk.END)

# ------------------- Main Window --------------------
connect_db()

root = tk.Tk()
root.title("Student Database Management System")
root.geometry("700x500")

# Entry Fields
tk.Label(root, text="Name").place(x=20, y=20)
name_entry = tk.Entry(root)
name_entry.place(x=100, y=20)

tk.Label(root, text="Age").place(x=20, y=60)
age_entry = tk.Entry(root)
age_entry.place(x=100, y=60)

tk.Label(root, text="Grade").place(x=20, y=100)
grade_entry = tk.Entry(root)
grade_entry.place(x=100, y=100)

# Buttons
tk.Button(root, text="Add", command=on_add).place(x=250, y=20)
tk.Button(root, text="Update", command=on_update).place(x=250, y=60)
tk.Button(root, text="Delete", command=on_delete).place(x=250, y=100)

# Search
tk.Label(root, text="Search by name:").place(x=400, y=20)
search_entry = tk.Entry(root)
search_entry.place(x=520, y=20)
tk.Button(root, text="Search", command=on_search).place(x=520, y=50)
tk.Button(root, text="Refresh", command=view_students).place(x=590, y=50)

# Treeview
columns = ("ID", "Name", "Age", "Grade")
tree = ttk.Treeview(root, columns=columns, show='headings')
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor=tk.CENTER, width=100)
tree.place(x=20, y=150, width=660, height=300)
tree.bind("<<TreeviewSelect>>", on_select)

view_students()
root.mainloop()
