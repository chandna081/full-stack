from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# Database connection
def get_db():
    return sqlite3.connect("database.db")

# Create tables
with get_db() as con:
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        password TEXT,
        role TEXT
    )
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        location TEXT
    )
    """)

# Home
@app.route("/")
def home():
    return redirect("/login")

# Register
@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        role = request.form["role"]

        con = get_db()
        cur = con.cursor()
        cur.execute("INSERT INTO users VALUES (NULL,?,?,?,?)",
                    (name,email,password,role))
        con.commit()
        return redirect("/login")

    return render_template("register.html")

# Login
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        con = get_db()
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE email=? AND password=?",
                    (email,password))
        user = cur.fetchone()

        if user:
            session["user"] = user
            return redirect("/dashboard")

    return render_template("login.html")

# Dashboard
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")
    return render_template("dashboard.html", user=session["user"])

# Post Job (Admin)
@app.route("/post_job", methods=["GET","POST"])
def post_job():
    if request.method == "POST":
        title = request.form["title"]
        company = request.form["company"]
        location = request.form["location"]
        apply_link = request.form["apply_link"]

        con = get_db()
        cur = con.cursor()
        cur.execute(
        "INSERT INTO jobs (title, company, location, apply_link) VALUES (?, ?, ?, ?)",
        (title, company, location, apply_link)
)

        
        con.commit()
        return redirect("/jobs")

    return render_template("post_job.html")

# View Jobs
@app.route("/jobs")
def jobs():
    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT * FROM jobs")
    jobs = cur.fetchall()
    return render_template("jobs.html", jobs=jobs)

# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)
with get_db() as con:
    cur = con.cursor()
    try:
        cur.execute("ALTER TABLE jobs ADD COLUMN apply_link TEXT")
        con.commit()
    except:
        pass   # column already exists
