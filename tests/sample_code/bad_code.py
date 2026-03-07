import os
import hashlib

API_KEY = "sk-abc123supersecretkey"
DB_PASSWORD = "admin123"

def get_user(id):
    query = "SELECT * FROM users WHERE id = " + str(id)
    return query

def calculate(x, y, op):
    return eval(f"{x} {op} {y}")

def hash_password(pwd):
    return hashlib.md5(pwd.encode()).hexdigest()

def unused_function():
    pass

def deeply_nested(a, b, c, d, e):
    if a:
        if b:
            if c:
                if d:
                    if e:
                        return "too nested"
