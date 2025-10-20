from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ---------- Database Setup ----------
def init_db():
    conn = sqlite3.connect('employee.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS employees
                    (id INTEGER PRIMARY KEY AUTOINCREMENT,
                     name TEXT NOT NULL,
                     department TEXT NOT NULL,
                     salary REAL NOT NULL);''')
    conn.close()

# ---------- Home Page (View Employees) ----------
@app.route('/')
def index():
    conn = sqlite3.connect('employee.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()
    conn.close()
    return render_template('index.html', employees=data)

# ---------- Add Employee ----------
@app.route('/add', methods=['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        name = request.form['name']
        dept = request.form['department']
        salary = request.form['salary']

        conn = sqlite3.connect('employee.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO employees (name, department, salary) VALUES (?, ?, ?)",
                       (name, dept, salary))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

# ---------- Edit Employee ----------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    conn = sqlite3.connect('employee.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees WHERE id=?", (id,))
    employee = cursor.fetchone()

    if request.method == 'POST':
        name = request.form['name']
        dept = request.form['department']
        salary = request.form['salary']

        cursor.execute("UPDATE employees SET name=?, department=?, salary=? WHERE id=?",
                       (name, dept, salary, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', employee=employee)

# ---------- Delete Employee ----------
@app.route('/delete/<int:id>')
def delete_employee(id):
    conn = sqlite3.connect('employee.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
