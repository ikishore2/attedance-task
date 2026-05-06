from flask import Flask, render_template, request, redirect, session
import sqlite3
from datetime import date

app = Flask(__name__)
app.secret_key = "secret123"
DB = "attendance.db"

# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS users(
        username TEXT,
        password TEXT,
        role TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS students(
        id TEXT PRIMARY KEY,
        name TEXT,
        class TEXT,
        section TEXT,
        parent_name TEXT,
        phone TEXT,
        email TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        date TEXT,
        status TEXT
    )""")

    # Admin
    c.execute("INSERT OR IGNORE INTO users VALUES ('admin','1234','admin')")

    # 20+ Students
    students = [
        ("STU001","Arun Kumar","10","A","Ramesh","9876543210","parent1@gmail.com"),
        ("STU002","Ravi Sharma","10","A","Suresh","9876543211","parent2@gmail.com"),
        ("STU003","Karthik Iyer","10","B","Mani","9876543212","parent3@gmail.com"),
        ("STU004","Vijay Kumar","10","B","Raju","9876543213","parent4@gmail.com"),
        ("STU005","Ajith Singh","10","C","Mohan","9876543214","parent5@gmail.com"),
        ("STU006","Rahul Verma","9","A","Sanjay","9876543215","parent6@gmail.com"),
        ("STU007","Deepak Patel","9","A","Mahesh","9876543216","parent7@gmail.com"),
        ("STU008","Manoj Nair","9","B","Suresh","9876543217","parent8@gmail.com"),
        ("STU009","Santhosh Das","9","B","Kannan","9876543218","parent9@gmail.com"),
        ("STU010","Praveen Gupta","9","C","Ravi","9876543219","parent10@gmail.com"),
        ("STU011","Dinesh Reddy","8","A","Naresh","9876543220","parent11@gmail.com"),
        ("STU012","Gokul Singh","8","A","Bharath","9876543221","parent12@gmail.com"),
        ("STU013","Naveen Kumar","8","B","Raghav","9876543222","parent13@gmail.com"),
        ("STU014","Surya Iyer","8","B","Sundar","9876543223","parent14@gmail.com"),
        ("STU015","Hari Sharma","8","C","Ganesh","9876543224","parent15@gmail.com"),
        ("STU016","Vignesh Patel","7","A","Kumar","9876543225","parent16@gmail.com"),
        ("STU017","Ashwin Das","7","A","Prakash","9876543226","parent17@gmail.com"),
        ("STU018","Lokesh Nair","7","B","Suresh","9876543227","parent18@gmail.com"),
        ("STU019","Balaji Gupta","7","B","Mohan","9876543228","parent19@gmail.com"),
        ("STU020","Saravanan Reddy","7","C","Ravi","9876543229","parent20@gmail.com")
    ]

    for s in students:
        try:
            c.execute("INSERT INTO students VALUES (?,?,?,?,?,?,?)", s)
        except:
            pass

    conn.commit()
    conn.close()

init_db()

# ---------- ALERT SYSTEM ----------
def send_sms(phone, name):
    print(f"SMS sent to {phone}: {name} is ABSENT")

def send_email(email, name):
    print(f"Email sent to {email}: {name} is ABSENT")

# ---------- LOGIN ----------
@app.route('/', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Admin check
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("SELECT role FROM users WHERE username=? AND password=?", (username,password))
        user = c.fetchone()
        conn.close()

        if user:
            session['role'] = 'admin'
            return redirect('/admin')

        # Student login
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("SELECT * FROM students WHERE id=?", (username,))
        student = c.fetchone()
        conn.close()

        if student:
            session['student_id'] = username
            return redirect('/student')

    return render_template('login.html')

# ---------- ADMIN ----------
@app.route('/admin')
def admin():
    if session.get('role') != 'admin':
        return redirect('/')

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM students")
    students = c.fetchall()
    conn.close()

    return render_template('admin.html', students=students)

@app.route('/mark', methods=['POST'])
def mark():
    sid = request.form['student_id']
    status = request.form['status']

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("INSERT INTO attendance VALUES(NULL,?,?,?)",
              (sid, str(date.today()), status))

    c.execute("SELECT name, phone, email FROM students WHERE id=?", (sid,))
    data = c.fetchone()

    conn.commit()
    conn.close()

    if status == "Absent":
        send_sms(data[1], data[0])
        send_email(data[2], data[0])

    return redirect('/admin')

# ---------- STUDENT ----------
@app.route('/student')
def student():
    sid = session.get('student_id')

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM attendance WHERE student_id=?", (sid,))
    data = c.fetchall()
    conn.close()

    return render_template('student.html', data=data, sid=sid)

# ---------- LOGOUT ----------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)