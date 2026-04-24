import mysql.connector as sq

def connection():
    con = sq.connect(host="localhost", user="Musk21an", password="Musk2113an")
    cur = con.cursor()

    cur.execute("CREATE DATABASE IF NOT EXISTS railway_management_system")
    cur.execute("USE railway_management_system")

    tables = ["Rajdhani_Express", "Duronto_Express", "Shatabdi_Express"]

    for table in tables:
        cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {table}(
            id_of_train VARCHAR(20) PRIMARY KEY,
            platform_number VARCHAR(10),
            train_date VARCHAR(20),
            Time_of_Arrival VARCHAR(20),
            Total_Passenger INT,
            Total_Staff INT,
            Route_of_train VARCHAR(200),
            source VARCHAR(50),
            destination VARCHAR(50),
            stops VARCHAR(200),
            cost_of_1A INT,
            cost_of_2A INT,
            cost_of_3A INT,
            cost_of_FC INT,
            cost_of_SL INT,
            cost_of_2S INT,
            total_distance INT,
            per_km_1A FLOAT,
            per_km_2A FLOAT,
            per_km_3A FLOAT,
            per_km_FC FLOAT,
            per_km_SL FLOAT,
            per_km_2S FLOAT,
            remaining_seats INT
        )
        """)

        try:
            cur.execute(f"ALTER TABLE {table} ADD segment_distance VARCHAR(200)")
        except:
            pass

    cur.execute("""
    CREATE TABLE IF NOT EXISTS passengers(
        id INT AUTO_INCREMENT PRIMARY KEY
    )
    """)

    return con