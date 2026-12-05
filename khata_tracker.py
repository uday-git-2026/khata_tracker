# FINAL BOSS PROJECT: DIGITAL KHATA & BUDGET TRACKER (v1)


import json
import os

DATA_FILE = "khata_data.json"

def load_khata():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []

def save_khata():
    with open(DATA_FILE, "w") as file:
        json.dump(khata, file, indent=4)


# 1. THE DATABASE (Empty list that will hold our dictionaries
khata= load_khata()


# 2. WORKER 1: Add a new daily entry
def add_entry():
    print("\n--- ADD NEW ENTRY --- ")
    shop = input("Shop or person name: ")
    item = input("Item bought: ")
    amount = int(input("Amount (in Rs): "))
    category = input("Catagory (essential / wested): ").lower()
    status = input("Status (paid / unpaid): ").lower()
    date = input("Date (dd/mm/year):")


  # Pack those 6 variables into a dictionary called entry
    entry = {
    "shop": shop,
    "item": item,
    "amount": amount,
    "category": category,
    "status": status,
    "date": date,
 }

 # Append entry into the khata list
    khata.append (entry)
    save_khata()
    print(f"Saved! {item} (Rs {amount}) added to Khata.")

 
# WORKER 2: View all entries cleanly
def view_khata():
    print("\n--- YOUR KHATA ---")
    if len(khata)  == 0:
        print("Khata is empty!")
        return


    for entry in khata :
      print(f"{entry['date']} | {entry['shop']} | {entry['item']} | Rs {entry['amount']} | {entry['category']} | {entry['status']}")



# WORKER 3: Show only unpaid entries & total owe
def unpaid_report():
    print("\n--- UNPAID KHATA ---")
    total_unpaid = 0

    for entry in khata:
      if entry["status"] == "unpaid":
         print(f"{entry['date']} | {entry['shop']} | {entry['item']} | Rs {entry['amount']} | ")
         total_unpaid += entry["amount"]

    print(f"Total Unpaid: Rs {total_unpaid}")

def total_spent():
    print("\n--- TOTAL SPENT ---")
    total=0

    for entry in khata:  
        total += entry["amount"] 

    print(f"Total Spent: Rs {total}")

def mark_paid():
    print("\n--- MARK AS PAID ---")
    item_name = input("Which item did you pay for?").lower()

    for entry in khata:
        if entry["item"].lower() == item_name and entry["status"] == "unpaid":
            entry["status"] = "paid"
            save_khata()
            print(f"Marked as paid!, ")
            return

    print("No unpaid entry found for that item.")

def delete_entry():
    print("\n--- DELETE ENTRY ---")
    item_name = input("Which item do you want to delete?").lower()

    for entry in khata:
        if entry["item"].lower() ==item_name:
            khata.remove(entry)
            save_khata()
            print(f"Deleted {item_name} from khata.")
            return

    print("No entry found for that item.")

    
# 3. MAIN MENU (Control Panel)
while True:
    print("\n=== KHATA TRACKER MENU ===")
    print("1. Add New Entry")
    print("2. View Full Khata ")
    print("3. Unpaid Report")
    print("4. Total Spent")
    print("5.  Mark as Paid")
    print("6. Delete Entry")
    print("7. Exit")

    choice = input("Choose a option (1-7): ")
    
    if choice == "1":
        add_entry()
    elif choice == "2":
        view_khata()
    elif choice == "3":
        unpaid_report()
    elif choice == "4":
            total_spent()
    elif choice == "5":    
        mark_paid()
    elif choice == "6":
       delete_entry()    
    elif choice == "7":
        print("Goodbye! Khata closed.")
        break
    else:
         print("Invalid choice! please type 1, 2, 3, 4, 5  6 or 7.")     

         