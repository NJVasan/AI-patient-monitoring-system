import sqlite3

def init_db():
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users(
        username TEXT PRIMARY KEY,
        password TEXT,
        role TEXT
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        caretaker1 TEXT,
        caretaker2 TEXT,
        caretaker3 TEXT,
        department TEXT,
        entered_by TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS vitals(
        patient_id INTEGER,
        heart_rate INTEGER,
        spo2 INTEGER,
        temperature REAL,
        systolic_bp INTEGER,
        diastolic_bp INTEGER,
        respiratory_rate INTEGER,
        glucose_level INTEGER,
        risk TEXT
    )""")
    conn.commit()
    conn.close()

def add_user(username, password, role):
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()
    c.execute("INSERT INTO users VALUES(?,?,?)", (username, password, role))
    conn.commit()
    conn.close()

def login_user(username, password):
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = c.fetchone()
    conn.close()
    return user

def add_patient(name, age, phone1, phone2, phone3, department, entered_by):
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    c.execute("""INSERT INTO patients
    (name, age, caretaker1, caretaker2, caretaker3, department, entered_by)
    VALUES(?,?,?,?,?,?,?)""",
    (name, age, phone1, phone2, phone3, department, entered_by))

    patient_id = c.lastrowid
    conn.commit()
    conn.close()
    return patient_id




def add_vitals(patient_id, vitals, risk):
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()
    c.execute("""INSERT INTO vitals VALUES(?,?,?,?,?,?,?,?,?)""",
              (patient_id, *vitals, risk))
    conn.commit()
    conn.close()
