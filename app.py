from flask import Flask, render_template, request, redirect, session
from db import connection
from utils import calculate_price
from datetime import datetime
from pdf_generator import generate_pdf

app = Flask(__name__)
app.secret_key = "secret123"


# ================= HOME =================
@app.route("/")
def home():
    return redirect("/login")


# ================= REGISTER =================
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        con = connection()
        cur = con.cursor()

        # check if user exists
        cur.execute("SELECT * FROM passengers WHERE username=%s", (u,))
        if cur.fetchone():
            return "❌ Username already exists"

        cur.execute(
            "INSERT INTO passengers(username,password) VALUES(%s,%s)",
            (u, p)
        )
        con.commit()

        return redirect("/login")

    return render_template("register.html")


# ================= LOGIN =================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        con = connection()
        cur = con.cursor(dictionary=True)

        cur.execute(
            "SELECT * FROM passengers WHERE username=%s AND password=%s",
            (u, p)
        )
        user = cur.fetchone()

        if user:
            session["user"] = u
            return redirect("/dashboard")
        else:
            return "❌ Invalid credentials"

    return render_template("login.html")


# ================= LOGOUT =================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ================= DASHBOARD =================
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    return render_template("dashboard.html", user=session["user"])


# ================= VIEW TRAINS =================
@app.route("/trains")
def trains():
    if "user" not in session:
        return redirect("/login")

    con = connection()
    cur = con.cursor(dictionary=True)

    # You can later make this dynamic (Rajdhani/Duronto/etc)
    cur.execute("SELECT * FROM Rajdhani_Express")
    data = cur.fetchall()

    return render_template("trains.html", trains=data)


# ================= BOOK PAGE =================
@app.route("/book/<train_id>", methods=["GET", "POST"])
def book(train_id):
    if "user" not in session:
        return redirect("/login")

    con = connection()
    cur = con.cursor(dictionary=True)

    cur.execute(
        "SELECT * FROM Rajdhani_Express WHERE id_of_train=%s",
        (train_id,)
    )
    train = cur.fetchone()

    if not train:
        return "❌ Train not found"

    # Build station list
    stations = [train['source']] + train['stops'].split(",") + [train['destination']]
    stations = list(dict.fromkeys(stations))

    if request.method == "POST":
        boarding = request.form["boarding"]
        destination = request.form["destination"]
        coach = request.form["coach"]
        count = int(request.form["count"])

        # seat check
        if train['remaining_seats'] < count:
            return "❌ Not enough seats"

        try:
            price = calculate_price(train, boarding, destination, coach)
        except:
            return "❌ Price error"

        total = 0
        plist = []

        booking_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # loop passengers
        for i in range(count):
            name = request.form.get(f"name_{i}")
            age = int(request.form.get(f"age_{i}"))
            gender = request.form.get(f"gender_{i}")

            cur.execute("""
            INSERT INTO passengers(username,train_id,name,age,gender,coach_type,price,boarding,destination,booking_time)
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,(session["user"],train_id,name,age,gender,coach,price,boarding,destination,booking_time))

            plist.append(name)
            total += price

        # reduce seats
        cur.execute("""
        UPDATE Rajdhani_Express
        SET remaining_seats = remaining_seats - %s
        WHERE id_of_train=%s
        """,(count,train_id))

        con.commit()

        # generate PDF
        details = [
            f"Train: {train_id}",
            f"Route: {train['Route_of_train']}",
            f"Boarding: {boarding}",
            f"Destination: {destination}",
            f"Coach: {coach}",
            f"Passengers: {', '.join(plist)}",
            f"Total: ₹{total}",
            f"Booking Time: {booking_time}"
        ]

        file = f"static/ticket_{train_id}.pdf"
        generate_pdf(details, file)

        return render_template("success.html", total=total, file=file)

    return render_template("book.html", train=train, stations=stations)


# ================= LIVE PRICE API =================
@app.route("/price/<train_id>")
def get_price(train_id):
    b = request.args.get("b")
    d = request.args.get("d")
    c = request.args.get("c")

    con = connection()
    cur = con.cursor(dictionary=True)

    cur.execute(
        "SELECT * FROM Rajdhani_Express WHERE id_of_train=%s",
        (train_id,)
    )
    train = cur.fetchone()

    if not train:
        return "0"

    try:
        price = calculate_price(train, b, d, c)
        return str(price)
    except:
        return "0"


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)