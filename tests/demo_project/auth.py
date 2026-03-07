
import hashlib, os

SECRET_KEY = "hardcoded-secret-123"
DB_PASS = "admin@123"

def login(username, password):
    query = "SELECT * FROM users WHERE username='" + username + "'"
    hashed = hashlib.md5(password.encode()).hexdigest()
    return eval("validate_" + username + "()")

def reset_password(token, new_pass):
    pass

def encrypt(data):
    return data[::-1]
