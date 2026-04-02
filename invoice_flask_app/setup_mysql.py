import mysql.connector

# Temporary connection using default socket
try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",       # Root user
        password=""        # Blank password, try empty string
    )
except mysql.connector.errors.ProgrammingError:
    print("Root login failed. Using system socket auth (macOS).")
    # Use system socket
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        unix_socket="/tmp/mysql.sock"
    )

cursor = conn.cursor()

# Create the database if it doesn't exist
cursor.execute("CREATE DATABASE IF NOT EXISTS invoice_system;")

# Create a dedicated user for Flask app
cursor.execute("CREATE USER IF NOT EXISTS 'invoice_user'@'localhost' IDENTIFIED BY 'password123';")
cursor.execute("GRANT ALL PRIVILEGES ON invoice_system.* TO 'invoice_user'@'localhost';")
cursor.execute("FLUSH PRIVILEGES;")

print("User invoice_user created successfully!")

cursor.close()
conn.close()