from db import connection

def passenger_register():
    con = connection()
    cur = con.cursor()

    print("\n===== REGISTER =====")
    u = input("Username: ")
    p = input("Password: ")

    cur.execute("SELECT * FROM passengers WHERE username=%s",(u,))
    if cur.fetchone():
        print("❌ Username exists")
        return

    cur.execute("INSERT INTO passengers(username,password) VALUES(%s,%s)",(u,p))
    con.commit()
    print("✅ Registered")

def passenger_login():
    con = connection()
    cur = con.cursor()

    print("\n===== LOGIN =====")
    u = input("Username: ")
    p = input("Password: ")

    cur.execute("SELECT * FROM passengers WHERE username=%s AND password=%s",(u,p))
    if cur.fetchone():
        print("✅ Login Success")
        return u
    else:
        print("❌ Invalid")
        return None

def admin_login():
    return input("Username: ")=="admin" and input("Password: ")=="1234"