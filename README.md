# campus-management-system
# 🎓 Smart Campus System

**Smart Campus System** is a Python-based console application designed to manage basic college and campus activities using MySQL as its database. It provides separate functionalities for students and administrators, making campus management easier and more organized.

The system allows students to register, log in, view campus facilities, check library books, submit complaints, access services, and provide feedback. Administrators can manage students, teachers, complaints, services, feedback, and library books.

---

## 🚀 Features

### 👨‍🎓 Student Module

- **Student Registration:** Register students with ID, name, class, and division.
- **Student Login:** Log in using Student ID.
- **Campus Facilities:** View available teachers and campus information.
- **Library:** View available library books.
- **Complaint Management:**
  - Submit complaints.
  - Check complaint status.
- **Campus Services:** View available campus services and their status.
- **Feedback:** Submit feedback to the administration.
- **Logout:** Exit the student dashboard.

### 👨‍💼 Admin Module

- **Student Management:**
  - Add new students.
  - Remove students.
  - Display student records.
- **Teacher Management:**
  - Add teachers.
  - Remove teachers.
  - Display teacher records.
- **Complaint Management:**
  - View student complaints.
  - Update complaint status.
- **Service Management:**
  - Add new services.
  - View services.
  - Allocate services.
  - Remove services.
- **Feedback Management:** View student feedback.
- **Library Management:**
  - Add books.
  - View books.
  - Remove books.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| MySQL | Database management |
| MySQL Connector | Python-MySQL connectivity |
| SQL | Database operations |
| VS Code / PyCharm | Development environment |
| Git & GitHub | Version control and project hosting |

### Python Concepts Used

- Object-Oriented Programming (OOP)
- Classes and Objects
- Constructors (`__init__`)
- Conditional Statements
- Match-Case Statements
- Loops (`while`, `for`)
- Functions and Variables
- Exception-free basic database operations

---

## 📁 Project Structure

```text
Smart-Campus-System/
│
├── main.py
├── README.md
└── requirements.txt
```

*Note: Your Python source file can be named `main.py`. Adjust the filename if you use a different name.*

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Smart-Campus-System.git
```

### 2. Open the Project

```bash
cd Smart-Campus-System
```

### 3. Install Required Package

```bash
pip install mysql-connector-python
```

Alternatively:

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL Database

Start your MySQL server and create the database:

```sql
CREATE DATABASE campus;
USE campus;
```

Create the required tables:

**Student Login Table**

```sql
CREATE TABLE login (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    classs VARCHAR(50),
    division VARCHAR(20)
);
```

**Teacher Table**

```sql
CREATE TABLE teacher (
    idd INT PRIMARY KEY,
    name VARCHAR(100),
    subject VARCHAR(100)
);
```

**Complaint Table**

```sql
CREATE TABLE complain (
    id INT,
    name VARCHAR(100),
    comp TEXT,
    status VARCHAR(50)
);
```

**Service Table**

```sql
CREATE TABLE service (
    name VARCHAR(100),
    charge INT,
    status VARCHAR(50)
);
```

**Feedback Table**

```sql
CREATE TABLE feedback (
    id INT,
    name VARCHAR(100),
    feedback TEXT
);
```

**Book Table**

```sql
CREATE TABLE book (
    name VARCHAR(200),
    status VARCHAR(50)
);
```

### 5. Configure Database Connection

Update the MySQL connection details in your Python file according to your system:

```python
mycon = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="campus"
)
```

### 6. Run the Project

```bash
python main.py
```

---

## 🖥️ Application Menu

### Main Menu

```text
==========================
     SMART CAMPUS SYSTEM
==========================

1. Register
2. Login
3. Exit

Enter Choice:
```

### Login Menu

```text
1. Student Login
2. Admin Login
3. Exit
```

### Student Dashboard

```text
1. View Campus Facility
2. Book
3. Complain
4. Service
5. FeedBack
6. Log Out
```

### Admin Dashboard

```text
1. Student Manage
2. Teacher Manage
3. Complain Manage
4. Service Manage
5. FeedBack Manage
6. Book Manage
7. Log Out
```

---

## 🔐 Database Connectivity

The project uses `mysql.connector` to establish a connection between Python and MySQL.

It performs database operations such as:

- `INSERT` – Add new records.
- `SELECT` – Retrieve records.
- `UPDATE` – Modify existing records.
- `DELETE` – Remove records.
- `COMMIT` – Save database changes.

---

## 🎯 Project Objectives

1. To develop a simple campus management system.
2. To understand Python and MySQL database connectivity.
3. To implement basic CRUD operations.
4. To manage student and teacher information.
5. To provide a complaint and feedback management system.
6. To understand the practical implementation of Object-Oriented Programming.

---

## 🔮 Future Improvements

- Secure login using passwords and authentication.
- Admin and student role-based access control.
- GUI using Tkinter or a web interface using Flask/FastAPI.
- Book issuing and returning functionality.
- Individual complaint tracking.
- Better input validation and error handling.
- Student attendance management.
- Online fee management.

---

## 👨‍💻 Developer

**Developed by:** Prince

**Project Name:** Smart Campus System

**Programming Language:** Python

**Database:** MySQL

**Project Type:** Console-Based Database Management System

---

## 📜 License

This project is created for educational and learning purposes. You are welcome to explore and modify it for your own learning.

---

⭐ If you find this project useful, consider giving this repository a star!