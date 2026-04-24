from train import insert_data, display_table
from booking import book_ticket
from auth import passenger_login, passenger_register, admin_login

def select_train():
    print("\n1. Rajdhani\n2. Duronto\n3. Shatabdi")
    return ["Rajdhani_Express","Duronto_Express","Shatabdi_Express"][int(input("Select: "))-1]

def menu():
    print("Welcome to Railway Management and Booking Program")

    while True:
        print("""
========= MAIN MENU =========
1. Admin
2. Passenger
3. Exit
""")
        ch = input("Choice: ")

        # ================= ADMIN =================
        if ch == '1':
            if admin_login():
                table = select_train()

                while True:
                    print("""
========= ADMIN PANEL =========
1. Add Train
2. View Trains
3. Back
""")
                    c = input("Choice: ")

                    if c == '1':
                        insert_data(table)

                    elif c == '2':
                        display_table(table)

                    elif c == '3':
                        break

        # ================= PASSENGER =================
        elif ch == '2':
            while True:
                print("""
========= PASSENGER =========
1. Register
2. Login
3. Back
""")
                c = input("Choice: ")

                if c == '1':
                    passenger_register()

                elif c == '2':
                    user = passenger_login()
                    if user:
                        table = select_train()

                        while True:
                            print("""
========= PASSENGER MENU =========
1. View Trains
2. Book Ticket
3. Back
""")
                            c2 = input("Choice: ")

                            if c2 == '1':
                                display_table(table)

                            elif c2 == '2':
                                book_ticket(table, user)

                            elif c2 == '3':
                                break

                elif c == '3':
                    break

        # ================= EXIT =================
        elif ch == '3':
            print("Exiting program...")
            break

        else:
            print("❌ Invalid choice")

# ================= RUN =================
menu()