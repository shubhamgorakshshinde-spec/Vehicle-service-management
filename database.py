import sqlite3

def connect_db():
    conn = sqlite3.connect("vehicle_service.db")
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS services (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT,
        vehicle_number TEXT,
        service_type TEXT,
        service_date TEXT,
        amount REAL
    )
    """)
    conn.commit()
    conn.close()

def insert_record(customer_name, vehicle_number, service_type, service_date, amount):
    conn = sqlite3.connect("vehicle_service.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO services VALUES (NULL, ?, ?, ?, ?, ?)",
                (customer_name, vehicle_number, service_type, service_date, amount))
    conn.commit()
    conn.close()

def fetch_records():
    conn = sqlite3.connect("vehicle_service.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM services")
    rows = cur.fetchall()
    conn.close()
    return rows

def delete_record(record_id):
    conn = sqlite3.connect("vehicle_service.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM services WHERE id=?", (record_id,))
    conn.commit()
    conn.close()

def search_by_vehicle(keyword):
    conn = sqlite3.connect("vehicle_service.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM services WHERE vehicle_number LIKE ?", ('%' + keyword + '%',))
    rows = cur.fetchall()
    conn.close()
    return rows
