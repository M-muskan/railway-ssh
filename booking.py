from db import connection
from utils import calculate_price
from pdf_generator import generate_pdf
from datetime import datetime

def book_ticket(table, user):
    con = connection()
    cur = con.cursor(dictionary=True)

    train_id = input("Train ID: ")
    n = int(input("Tickets: "))

    cur.execute(f"SELECT * FROM {table} WHERE id_of_train=%s",(train_id,))
    train = cur.fetchone()

    if not train:
        print("❌ Train not found")
        return

    boarding = input("Boarding: ")
    destination = input("Destination: ")

    coach = input("Coach (1A/2A/3A/FC/SL/2S): ")

    price = calculate_price(train, boarding, destination, coach)

    total = price * n
    booking_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for i in range(n):
        name = input("Name: ")
        age = int(input("Age: "))
        gender = input("Gender: ")

        cur.execute("""
        INSERT INTO passengers(username,train_id,name,age,gender,coach_type,price,boarding,destination,booking_time)
        VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,(user,train_id,name,age,gender,coach,price,boarding,destination,booking_time))

    con.commit()

    details = [
        f"Train: {train_id}",
        f"Boarding: {boarding}",
        f"Destination: {destination}",
        f"Coach: {coach}",
        f"Total: ₹{total}"
    ]

    generate_pdf(details, f"ticket_{train_id}.pdf")
    print("✅ Ticket Booked")