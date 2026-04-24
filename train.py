from db import connection
from utils import build_route

def insert_data(table):
    con = connection()
    cur = con.cursor()

    route, source, destination, stops, distances = build_route()

    train_id = input("Train ID: ")
    platform = input("Platform: ")
    date = input("Date: ")
    time = input("Time: ")

    passengers = int(input("Total Passengers: "))  # FIXED
    staff = int(input("Staff: "))
    seats = int(input("Available Seats: "))

    cost_1A = int(input("1A: "))
    cost_2A = int(input("2A: "))
    cost_3A = int(input("3A: "))
    cost_FC = int(input("FC: "))
    cost_SL = int(input("SL: "))
    cost_2S = int(input("2S: "))

    dist_list = list(map(int, distances.split(",")))
    total_distance = sum(dist_list)

    per_km_1A = cost_1A / total_distance
    per_km_2A = cost_2A / total_distance
    per_km_3A = cost_3A / total_distance
    per_km_FC = cost_FC / total_distance
    per_km_SL = cost_SL / total_distance
    per_km_2S = cost_2S / total_distance

    data = (
        train_id, platform, date, time,
        passengers, staff,
        route, source, destination, stops,
        cost_1A, cost_2A, cost_3A,
        cost_FC, cost_SL, cost_2S,
        total_distance,
        per_km_1A, per_km_2A, per_km_3A,
        per_km_FC, per_km_SL, per_km_2S,
        seats, distances
    )

    cur.execute(f"INSERT INTO {table} VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", data)
    con.commit()
    print("✅ Train Added")

def display_table(table):
    con = connection()
    cur = con.cursor(dictionary=True)

    cur.execute(f"SELECT * FROM {table}")

    for row in cur.fetchall():
        print(row)