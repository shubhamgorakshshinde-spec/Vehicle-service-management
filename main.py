import tkinter as tk
from tkinter import ttk, messagebox
import database
from datetime import date

# Initialize database
database.connect_db()

root = tk.Tk()
root.title("Vehicle Service Management")
root.geometry("850x500")
root.config(bg="#f5f5f5")

# --- Input Frame ---
frame = tk.LabelFrame(root, text="Add Service Record", padx=10, pady=10, bg="#f5f5f5")
frame.pack(fill="x", padx=20, pady=10)

tk.Label(frame, text="Customer Name:", bg="#f5f5f5").grid(row=0, column=0, padx=10, pady=5, sticky="w")
tk.Label(frame, text="Vehicle Number:", bg="#f5f5f5").grid(row=0, column=2, padx=10, pady=5, sticky="w")
tk.Label(frame, text="Service Type:", bg="#f5f5f5").grid(row=1, column=0, padx=10, pady=5, sticky="w")
tk.Label(frame, text="Service Date:", bg="#f5f5f5").grid(row=1, column=2, padx=10, pady=5, sticky="w")
tk.Label(frame, text="Amount:", bg="#f5f5f5").grid(row=2, column=0, padx=10, pady=5, sticky="w")

customer_name = tk.Entry(frame, width=25)
vehicle_number = tk.Entry(frame, width=25)
service_type = tk.Entry(frame, width=25)
service_date = tk.Entry(frame, width=25)
amount = tk.Entry(frame, width=25)

customer_name.grid(row=0, column=1, padx=10, pady=5)
vehicle_number.grid(row=0, column=3, padx=10, pady=5)
service_type.grid(row=1, column=1, padx=10, pady=5)
service_date.grid(row=1, column=3, padx=10, pady=5)
amount.grid(row=2, column=1, padx=10, pady=5)

service_date.insert(0, date.today().strftime("%Y-%m-%d"))

# --- Search Frame ---
search_frame = tk.Frame(root, bg="#f5f5f5")
search_frame.pack(fill="x", padx=20, pady=5)

tk.Label(search_frame, text="Search by Vehicle Number:", bg="#f5f5f5").pack(side="left", padx=10)

search_var = tk.StringVar()
search_entry = tk.Entry(search_frame, textvariable=search_var, width=30)
search_entry.pack(side="left", padx=5)

def search_vehicle():
    keyword = search_var.get().strip()
    tree.delete(*tree.get_children())
    if keyword == "":
        data = database.fetch_records()
    else:
        data = database.search_by_vehicle(keyword)
    for row in data:
        tree.insert("", "end", values=row)

tk.Button(search_frame, text="Search", command=search_vehicle, bg="#FFC107", fg="black", width=12).pack(side="left", padx=10)
tk.Button(search_frame, text="Show All", command=lambda:[search_var.set(""), load_data()], bg="#9E9E9E", fg="white", width=12).pack(side="left", padx=5)

# --- Table Frame ---
table_frame = tk.Frame(root, bg="#f5f5f5")
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = ("id", "customer_name", "vehicle_number", "service_type", "service_date", "amount")
tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col.replace("_", " ").title())
    tree.column(col, width=120)

tree.pack(fill="both", expand=True)

# --- Functions ---
def load_data():
    tree.delete(*tree.get_children())
    for row in database.fetch_records():
        tree.insert("", "end", values=row)

def add_record():
    if not customer_name.get() or not vehicle_number.get() or not service_type.get() or not amount.get():
        messagebox.showwarning("Input Error", "Please fill all fields")
        return
    database.insert_record(customer_name.get(), vehicle_number.get(), service_type.get(),
                           service_date.get(), amount.get())
    load_data()
    messagebox.showinfo("Success", "Record added successfully!")
    clear_inputs()

def delete_selected():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select", "Select a record to delete")
        return
    record = tree.item(selected[0])["values"]
    database.delete_record(record[0])
    load_data()

def clear_inputs():
    customer_name.delete(0, tk.END)
    vehicle_number.delete(0, tk.END)
    service_type.delete(0, tk.END)
    service_date.delete(0, tk.END)
    service_date.insert(0, date.today().strftime("%Y-%m-%d"))
    amount.delete(0, tk.END)

# --- Buttons ---
btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Record", command=add_record, bg="#4CAF50", fg="white", width=15).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Delete Record", command=delete_selected, bg="#F44336", fg="white", width=15).grid(row=0, column=1, padx=10)
tk.Button(btn_frame, text="Refresh Table", command=load_data, bg="#2196F3", fg="white", width=15).grid(row=0, column=2, padx=10)
tk.Button(btn_frame, text="Clear Fields", command=clear_inputs, bg="#9E9E9E", fg="white", width=15).grid(row=0, column=3, padx=10)

# Load Data
load_data()

root.mainloop()

