import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Meghna@2003",
        database="library_db"
    )

    cursor = db.cursor(buffered=True)
    print("Connected to MySQL successfully!")

except mysql.connector.Error as err:
    print("Error:", err)