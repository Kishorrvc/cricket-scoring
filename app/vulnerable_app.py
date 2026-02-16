# Dummy script to test vulnerability scan
import sqlite3

def authenticate_user(username, password):
    # ❌ Hardcoded DB credentials
    db_user = "admin"
    db_password = "SuperSecret123"

    # Connect to database
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # ❌ SQL Injection vulnerability (string concatenation)
    query = "SELECT * FROM users WHERE username = '" + username + \
            "' AND password = '" + password + "'"

    print("Executing query:", query)  # Debug (also risky)

    cursor.execute(query)
    result = cursor.fetchone()

    conn.close()
    return result
