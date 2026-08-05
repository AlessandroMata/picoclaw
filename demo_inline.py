import sqlite3

API_KEY = "sk-live-51a3c9f0e2b74d18a9f6c0d3e7b21f44"

def get_user(db, user_id):
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    return db.execute(query).fetchone()

def divide(a, b):
    return a / b

def read_config(path):
    try:
        return open(path).read()
    except:
        pass

def run(cmd):
    import os
    os.system(cmd)