import sqlite3

# Database Setup
def init_db():
    conn = sqlite3.connect("hotel.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rooms (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        room_number TEXT UNIQUE,
        type TEXT,
        price REAL,
        status TEXT DEFAULT 'Available'
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        room_number TEXT,
        check_in_date TEXT,
        check_out_date TEXT,
        status TEXT DEFAULT 'Checked In'
    )
    """)
    conn.commit()
    conn.close()

# Function to add a room
def add_room(room_number, room_type, price):
    conn = sqlite3.connect("hotel.db")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO rooms (room_number, type, price) VALUES (?, ?, ?)",
                       (room_number, room_type, price))
        conn.commit()
        print("✅ Room added successfully!")
    except sqlite3.IntegrityError:
        print("⚠️ Room already exists!")
    conn.close()

# Function to check available rooms
def check_available_rooms():
    conn = sqlite3.connect("hotel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM rooms WHERE status='Available'")
    rooms = cursor.fetchall()
    conn.close()
    return rooms

# Function to book a room
def book_room(name, phone, room_number, check_in_date):
    conn = sqlite3.connect("hotel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT status FROM rooms WHERE room_number=?", (room_number,))
    room = cursor.fetchone()
    
    if room and room[0] == 'Available':
        try:
            cursor.execute("INSERT INTO customers (name, phone, room_number, check_in_date) VALUES (?, ?, ?, ?)",
                           (name, phone, room_number, check_in_date))
            cursor.execute("UPDATE rooms SET status='Occupied' WHERE room_number=?", (room_number,))
            conn.commit()
            print("✅ Room booked successfully!")
        except sqlite3.IntegrityError:
            print("⚠️ Error booking room!")
    else:
        print("⚠️ Room is not available!")
    conn.close()

# Function to check out a customer
def check_out(room_number):
    conn = sqlite3.connect("hotel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers WHERE room_number=? AND status='Checked In'", (room_number,))
    customer = cursor.fetchone()
    
    if customer:
        check_out_date = input("Enter check-out date (YYYY-MM-DD): ")
        cursor.execute("UPDATE customers SET status='Checked Out', check_out_date=? WHERE room_number=?",
                       (check_out_date, room_number))
        cursor.execute("UPDATE rooms SET status='Available' WHERE room_number=?", (room_number,))
        conn.commit()
        print("✅ Customer checked out successfully!")
    else:
        print("⚠️ No checked-in customer found in this room!")
    conn.close()

# Function to display menu options
def main():
    init_db()
    while True:
        print("\n🏨 HOTEL MANAGEMENT SYSTEM 🏨")
        print("1️⃣  Add Room")
        print("2️⃣  View Available Rooms")
        print("3️⃣  Book Room")
        print("4️⃣  Check Out")
        print("5️⃣  Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            room_number = input("Enter room number: ")
            room_type = input("Enter room type (Single/Double/Suite): ")
            try:
                price = float(input("Enter room price: "))
                add_room(room_number, room_type, price)
            except ValueError:
                print("⚠️ Invalid price! Please enter a numeric value.")
        
        elif choice == '2':
            rooms = check_available_rooms()
            if rooms:
                print("\n🛏️ Available Rooms 🛏️")
                for room in rooms:
                    print(f"Room {room[1]} | Type: {room[2]} | Price: {room[3]} | Status: {room[4]}")
            else:
                print("⚠️ No available rooms.")
        
        elif choice == '3':
            name = input("Enter customer name: ")
            phone = input("Enter customer phone: ")
            room_number = input("Enter room number to book: ")
            check_in_date = input("Enter check-in date (YYYY-MM-DD): ")
            book_room(name, phone, room_number, check_in_date)
        
        elif choice == '4':
            room_number = input("Enter room number to check out: ")
            check_out(room_number)
        
        elif choice == '5':
            print("👋 Exiting... Have a great day!")
            break
        
        else:
            print("⚠️ Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
