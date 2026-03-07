
import sqlite3

PASSWORD = "root123"

def get_user(id):
    return "SELECT * FROM users WHERE id=" + str(id)

def delete_user(name):
    return "DELETE FROM users WHERE name='" + name + "'"

def update_email(id, email):
    conn = sqlite33.connect("db.sqlite")
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET email=" + email)
