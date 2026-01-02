"""
Student Management System
A simple Flask application to manage student records using SQLite.
Built for beginners learning backend development.
"""

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

# Create Flask app
app = Flask(__name__)

# Database file name
DATABASE = 'students.db'


def get_db_connection():
    """
    Create and return a database connection.
    row_factory allows accessing columns by name.
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # This lets us access columns by name
    return conn


def init_db():
    """
    Initialize the database.
    Creates the students table if it doesn't exist.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT NOT NULL,
            course TEXT NOT NULL,
            marks INTEGER NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")


# ==================== ROUTES ====================

@app.route('/')
def index():
    """
    Home page - Display all students.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get all students from database
    cursor.execute('SELECT * FROM students')
    students = cursor.fetchall()
    
    conn.close()
    
    return render_template('index.html', students=students)


@app.route('/add', methods=['GET', 'POST'])
def add_student():
    """
    Add a new student.
    GET: Show the add student form.
    POST: Save the new student to database.
    """
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        roll_no = request.form['roll_no']
        course = request.form['course']
        marks = request.form['marks']
        
        # Insert into database
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO students (name, roll_no, course, marks)
            VALUES (?, ?, ?, ?)
        ''', (name, roll_no, course, marks))
        
        conn.commit()
        conn.close()
        
        # Redirect to home page
        return redirect(url_for('index'))
    
    # If GET request, show the form
    return render_template('add.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    """
    Edit an existing student.
    GET: Show the edit form with current student data.
    POST: Update the student in database.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        roll_no = request.form['roll_no']
        course = request.form['course']
        marks = request.form['marks']
        
        # Update the student in database
        cursor.execute('''
            UPDATE students
            SET name = ?, roll_no = ?, course = ?, marks = ?
            WHERE id = ?
        ''', (name, roll_no, course, marks, id))
        
        conn.commit()
        conn.close()
        
        # Redirect to home page
        return redirect(url_for('index'))
    
    # If GET request, get student data and show form
    cursor.execute('SELECT * FROM students WHERE id = ?', (id,))
    student = cursor.fetchone()
    conn.close()
    
    return render_template('edit.html', student=student)


@app.route('/delete/<int:id>')
def delete_student(id):
    """
    Delete a student from the database.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Delete the student
    cursor.execute('DELETE FROM students WHERE id = ?', (id,))
    
    conn.commit()
    conn.close()
    
    # Redirect to home page
    return redirect(url_for('index'))


# ==================== RUN APP ====================

if __name__ == '__main__':
    # Initialize database when app starts
    init_db()
    
    # Run the Flask app
    # debug=True shows errors in browser (helpful for learning)
    app.run(debug=True)
