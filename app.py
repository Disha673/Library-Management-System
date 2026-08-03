from flask import Flask, render_template, request, redirect, session
from config import db, cursor
from datetime import date, timedelta
from datetime import date
import bcrypt
app = Flask(__name__)
app.secret_key = "library123"

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        sql = "SELECT password, role FROM users WHERE username=%s"
        cursor.execute(sql, (username,))
        user = cursor.fetchone()

        if user:

            stored_password = user[0]
            role = user[1]

            if bcrypt.checkpw(password.encode(), stored_password.encode()):

                session["username"] = username
                session["role"] = role

                if role == "Student":
                    return redirect("/student")
                elif role == "Librarian":
                    return redirect("/librarian")
                elif role == "Admin":
                    return redirect("/admin")

        return "Invalid Username or Password"

    return render_template("login.html")
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]
        role = request.form["role"]

        if password != confirm_password:
            return "Passwords do not match!"

        # Hash the password
        hashed_password = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt()
        )

        sql = """
        INSERT INTO users(username, password, role)
        VALUES(%s, %s, %s)
        """

        cursor.execute(sql, (username, hashed_password.decode('utf-8'), role))
        db.commit()

        return redirect("/")

    return render_template("register.html")
@app.route("/admin")
def admin():

    if "username" not in session:
        return redirect("/")

    # Total Students
    cursor.execute("SELECT COUNT(*) FROM users WHERE role='Student'")
    total_students = cursor.fetchone()[0]

    # Total Librarians
    cursor.execute("SELECT COUNT(*) FROM users WHERE role='Librarian'")
    total_librarians = cursor.fetchone()[0]

    # Total Books
    cursor.execute("SELECT COUNT(*) FROM books")
    total_books = cursor.fetchone()[0]

    # Books Issued
    cursor.execute("""
    SELECT COUNT(*)
    FROM issued_books
    WHERE status='Issued'
    """)
    books_issued = cursor.fetchone()[0]

    # Books Returned
    cursor.execute("""
    SELECT COUNT(*)
    FROM issued_books
    WHERE status='Returned'
    """)
    books_returned = cursor.fetchone()[0]

    return render_template(
        "admin_dashboard.html",
        username=session["username"],
        total_students=total_students,
        total_librarians=total_librarians,
        total_books=total_books,
        books_issued=books_issued,
        books_returned=books_returned
    )
@app.route("/students")
def students():

    if "username" not in session:
        return redirect("/")

    cursor.execute("""
    SELECT id, username
    FROM users
    WHERE role='Student'
    """)

    students = cursor.fetchall()

    return render_template(
        "students.html",
        students=students
    )
@app.route("/student")
def student():

    if "username" not in session:
        return redirect("/")

    return render_template(
        "student_dashboard.html",
        username=session["username"]
    )
@app.route("/student_history/<username>")
def student_history(username):

    if "username" not in session:
        return redirect("/")

    cursor.execute("""
    SELECT
        b.title,
        ib.issue_date,
        ib.due_date,
        ib.return_date,
        ib.status
    FROM issued_books ib
    JOIN books b
        ON ib.book_id = b.id
    WHERE ib.student_username=%s
    """, (username,))

    history = cursor.fetchall()

    return render_template(
        "student_history.html",
        history=history,
        student=username
    )
@app.route("/librarians")
def librarians():

    if "username" not in session:
        return redirect("/")

    cursor.execute("""
    SELECT id, username
    FROM users
    WHERE role='Librarian'
    """)

    librarians = cursor.fetchall()

    return render_template(
        "librarians.html",
        librarians=librarians
    )
@app.route("/add_book", methods=["GET", "POST"])
def add_book():

    if "username" not in session:
        return redirect("/")

    if request.method == "POST":

        title = request.form["title"]
        author = request.form["author"]
        isbn = request.form["isbn"]
        category = request.form["category"]
        quantity = request.form["quantity"]

        sql = """
        INSERT INTO books(title, author, isbn, category, quantity)
        VALUES(%s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (title, author, isbn, category, quantity))
        db.commit()

        return redirect("/books")

    return render_template("add_book.html")
@app.route("/books")
def books():

    if "username" not in session:
        return redirect("/")

    search = request.args.get("search")

    if search:

        sql = """
        SELECT * FROM books
        WHERE title LIKE %s
        OR author LIKE %s
        OR isbn LIKE %s
        OR category LIKE %s
        """

        value = "%" + search + "%"

        cursor.execute(sql, (value, value, value, value))

    else:

        cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    return render_template("books.html", books=books)
@app.route("/edit_book/<int:id>", methods=["GET", "POST"])
def edit_book(id):

    if "username" not in session:
        return redirect("/")

    if request.method == "POST":

        title = request.form["title"]
        author = request.form["author"]
        isbn = request.form["isbn"]
        category = request.form["category"]
        quantity = request.form["quantity"]

        sql = """
        UPDATE books
        SET title=%s,
            author=%s,
            isbn=%s,
            category=%s,
            quantity=%s
        WHERE id=%s
        """

        cursor.execute(
            sql,
            (title, author, isbn, category, quantity, id)
        )

        db.commit()

        return redirect("/books")

    cursor.execute("SELECT * FROM books WHERE id=%s", (id,))
    book = cursor.fetchone()

    return render_template("edit_book.html", book=book)
@app.route("/delete_book/<int:id>")
def delete_book(id):

    if "username" not in session:
        return redirect("/")

    cursor.execute("DELETE FROM books WHERE id=%s", (id,))
    db.commit()

    return redirect("/books")
@app.route("/issue_book/<int:book_id>", methods=["GET", "POST"])
def issue_book(book_id):

    if "username" not in session:
        return redirect("/")

    if request.method == "GET":
        return render_template("issue_book.html")

    student_username = request.form["student_username"]

    # Check student
    sql = "SELECT * FROM users WHERE username=%s AND role='Student'"
    cursor.execute(sql, (student_username,))
    student = cursor.fetchone()

    if not student:
        return "Student not found!"

    # Check book
    sql = "SELECT quantity FROM books WHERE id=%s"
    cursor.execute(sql, (book_id,))
    book = cursor.fetchone()

    if not book:
        return "Book not found!"

    if book[0] <= 0:
        return "Book is Out of Stock!"

    issue_date = date.today()
    due_date = issue_date + timedelta(days=14)

    sql = """
    INSERT INTO issued_books
    (student_username, book_id, issue_date, due_date)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(sql, (
        student_username,
        book_id,
        issue_date,
        due_date
    ))

    sql = """
    UPDATE books
    SET quantity = quantity - 1
    WHERE id=%s
    """

    cursor.execute(sql, (book_id,))

    db.commit()

    return redirect("/books")

@app.route("/librarian")
def librarian():

    if "username" not in session:
        return redirect("/")

    return render_template(
        "librarian_dashboard.html",
        username=session["username"]
    )
@app.route("/issued_books")
def issued_books():

    if "username" not in session:
        return redirect("/")

    sql = """
    SELECT
        ib.id,
        ib.student_username,
        b.title,
        ib.issue_date,
        ib.due_date,
        ib.status
    FROM issued_books ib
    JOIN books b
        ON ib.book_id = b.id
    """

    cursor.execute(sql)
    issued = cursor.fetchall()

    return render_template(
        "issued_books.html",
        issued_books=issued
    )
@app.route("/return_book/<int:id>")
def return_book(id):

    cursor.execute("""
    SELECT book_id
    FROM issued_books
    WHERE id=%s
    """, (id,))

    book = cursor.fetchone()

    if book:

        book_id = book[0]
        cursor.execute(
            "SELECT due_date FROM issued_books WHERE id=%s",
            (id,)
        )
        due = cursor.fetchone()

        today = date.today()
        due_date = due[0]

        late_days = (today - due_date).days

        if late_days > 0:
            fine = late_days * 10
        else:
            fine = 0

        cursor.execute("""
        UPDATE issued_books
        SET
           status='Returned',
           return_date=%s,
           fine=%s
        WHERE id=%s
        """, (today, fine, id))

        

        cursor.execute("""
        UPDATE books
        SET quantity = quantity + 1
        WHERE id=%s
        """, (book_id,))

        db.commit()

    return redirect("/issued_books")
@app.route("/my_books")
def my_books():

    if "username" not in session:
        return redirect("/")
    cursor.execute("""
    SELECT
        ib.id,
        b.title,
        ib.issue_date,
        ib.due_date,
        ib.return_date,
        ib.status,
        ib.fine
    FROM issued_books ib
    JOIN books b
    ON ib.book_id = b.id
    WHERE ib.student_username=%s
    """, (session["username"],))

    books = cursor.fetchall()

    return render_template("my_books.html", books=books)
@app.route("/pay_fine/<int:id>", methods=["GET", "POST"])
def pay_fine(id):

    if "username" not in session:
        return redirect("/")

    if request.method == "POST":

        method = request.form["method"]

        cursor.execute("""
        UPDATE issued_books
        SET payment_status='Paid'
        WHERE id=%s
        """, (id,))

        db.commit()

        return redirect("/fine_details")

    cursor.execute("""
    SELECT
        b.title,
        ib.due_date,
        ib.return_date
    FROM issued_books ib
    JOIN books b
    ON ib.book_id=b.id
    WHERE ib.id=%s
    """, (id,))

    book = cursor.fetchone()

    title = book[0]
    due = book[1]
    returned = book[2]

    from datetime import date

    if returned:
        late_days = max((returned - due).days, 0)
    else:
        late_days = max((date.today() - due).days, 0)

    fine = late_days * 10

    return render_template(
        "payment.html",
        title=title,
        fine=fine
    )
@app.route("/fine_details")
def fine_details():

    if "username" not in session:
        return redirect("/")

    cursor.execute("""
    SELECT
        ib.id,
        b.title,
        ib.due_date,
        ib.return_date,
        ib.fine,
        ib.payment_status
    FROM issued_books ib
    JOIN books b
        ON ib.book_id=b.id
    WHERE student_username=%s
    """,(session["username"],))

    fines = cursor.fetchall()

    total_fine = 0

    for fine in fines:
        if fine[5] == "Unpaid":
            total_fine += fine[4]

    return render_template(
        "fine_details.html",
        fines=fines,
        total_fine=total_fine,
        username=session["username"]
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
if __name__ == "__main__":
    app.run(debug=True)
