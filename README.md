# 📚 Student Management System

A simple and beginner-friendly web application to manage student records. Built using Python, Flask, and SQLite.

---

## 🎯 Features

- **Add Student** - Add new student records
- **View Students** - See all students in a table
- **Edit Student** - Update student information
- **Delete Student** - Remove student records

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend programming language |
| Flask | Web framework |
| SQLite | Database |
| HTML/CSS | Frontend templates |

---

## 📁 Project Structure

```
student_management/
├── app.py              # Main Flask application
├── students.db         # SQLite database (auto-created)
├── templates/
│   ├── index.html      # Home page - list all students
│   ├── add.html        # Add student form
│   └── edit.html       # Edit student form
└── README.md           # This file
```

---

## 🗄️ Database Schema

**Table: students**

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key (auto increment) |
| name | TEXT | Student's name |
| roll_no | TEXT | Roll number |
| course | TEXT | Course name |
| marks | INTEGER | Student's marks |

---

## 🚀 How to Run

### Step 1: Install Flask

Open your terminal/command prompt and run:

```bash
pip install flask
```

### Step 2: Navigate to Project Folder

```bash
cd path/to/student_management
```

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Open in Browser

Go to: **http://127.0.0.1:5000/**

---

## 📋 Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page - view all students |
| `/add` | GET, POST | Add a new student |
| `/edit/<id>` | GET, POST | Edit a student |
| `/delete/<id>` | GET | Delete a student |

---

## 📸 Screenshots

1. **Home Page** - Displays all students in a table
2. **Add Student** - Form to add new student
3. **Edit Student** - Form to update student details

---

## 💡 What I Learned

- Basic Flask routing and templates
- CRUD operations with SQLite
- HTML forms with POST method
- Python database connectivity
- Jinja2 template engine

---

## 👨‍💻 Author

Built as a learning project for backend development fundamentals.

---

## 📝 License

This project is open source and free to use.
