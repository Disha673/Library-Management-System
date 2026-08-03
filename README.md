# 📚 Library Management System

A web-based Library Management System developed using Python, Flask, MySQL, HTML, and CSS. The application provides role-based access for Admin, Librarian, and Student users to efficiently manage library operations such as book management, issuing, and returning books.

---

## 📖 Project Overview

The Library Management System is designed to simplify daily library operations by providing a user-friendly interface for managing books and users. It includes separate dashboards for different user roles and maintains records of issued and returned books.

---

## ✨ Features

### 🔐 User Authentication
- Secure Login & Registration
- Password Encryption
- Session Management
- Role-Based Access Control

### 👨‍💼 Admin
- Manage users
- View system dashboards
- Monitor library activities

### 📚 Librarian
- Add Books
- Edit Book Details
- Delete Books
- View All Books
- Issue Books
- Return Books
- Track Issued Books

### 🎓 Student
- Login securely
- Search Available Books
- View Issued Books
- Check Due Dates

---

## 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Programming |
| Flask | Web Framework |
| MySQL | Database |
| HTML5 | Structure |
| CSS3 | Styling |
| Jinja2 | HTML Templates |
| Git | Version Control |
| GitHub | Project Hosting |

---

## 📂 Project Structure

```
Library-Management-System/
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── admin_dashboard.html
│   ├── librarian_dashboard.html
│   ├── student_dashboard.html
│   ├── books.html
│   └── issued_books.html
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙ Installation

### Clone the repository

```bash
git clone https://github.com/Disha673/Library-Management-System.git
```

### Move into the project folder

```bash
cd Library-Management-System
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure MySQL

1. Create a database named `library_db`
2. Import your SQL tables
3. Update database credentials in `app.py` or `config.py`

### Run the project

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📷 Screenshots

### Login Page

![alt text](image.png)

### Admin Dashboard

![alt text](image-1.png)

### Librarian Dashboard

![alt text](image-2.png)

### Student Dashboard

![alt text](image-3.png)

---

## 🚀 Future Enhancements

- Book Cover Image Upload
- QR Code for Books
- Barcode Scanner
- Email Reminder for Due Dates
- Fine Calculation
- PDF Report Generation
- Excel Export
- Analytics Dashboard
- Responsive Mobile Design
- Book Reservation System

---

## 👩‍💻 Author

Meghna Maiti

- GitHub: https://github.com/Disha673

---

## 📜 License

This project is developed for educational and learning purposes.