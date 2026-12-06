import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATA_FILE = "khata_data.json"

BUDGET_FILE = "budget.json"

def load_khata():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []
def save_khata(khata):
    with open(DATA_FILE, "w") as file:
        json.dump(khata, file, indent=4)
def load_budget():
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "r") as file:
            data = json.load(file)
            if isinstance(data, dict) and "Me" in data:
                return data
            old_budget = data.get("budget", 0) if isinstance(data, dict) else data
            return {"Me": old_budget, "Family": 0}
    return {"Me": 0, "Family": 0}

def save_budget(budgets):
    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)

@app.route("/", methods=["GET", "POST"])
def home():
    entries =load_khata()
    if request.method == "POST":
        entry = {
            "shop": request.form["shop"],
            "item": request.form["item"],
            "amount": int(request.form["amount"]),
            "category": request.form["category"],
            "status": request.form["status"],
            "person": request.form.get("person", "Me"),   
            "date": request.form["date"]
        }
        entries.append(entry)
        save_khata(entries)
        return redirect(url_for("home"))
    
    selected_month = request.args.get("month", "")
    selected_year = request.args.get("year", "")
    selected_category = request.args.get("category", "")
    
    selected_person = request.args.get("person", "")

    filtered = [
    (i, entry) for i, entry in enumerate(entries)
    if (not selected_month or entry.get("date", "").startswith(selected_month))
    and (not selected_year or entry.get("date", "").startswith(selected_year))
    and (not selected_category or entry.get("category", "") == selected_category)
    and (not selected_person or entry.get("person", "Me") == selected_person)
]   
    total = sum(entry["amount"] for _, entry in filtered)
    total_unpaid = sum(entry["amount"] for _, entry in filtered if entry["status"] == "unpaid")
    budgets = load_budget()
    if selected_person in budgets:
        budget = budgets[selected_person]
    else:
        budget = budgets["Me"] + budgets["Family"]
    remaining = budget - total
    category_totals = {}
    for _, entry in filtered:
        cat = entry.get("category", "uncategorized")
        category_totals[cat] = category_totals.get(cat, 0) + entry["amount"]
    return render_template("index.html", entries=filtered, total=total, total_unpaid=total_unpaid, selected_month=selected_month, budget=budget, remaining=remaining, category_totals=category_totals, selected_year=selected_year, selected_category=selected_category,selected_person=selected_person, budgets=budgets  )

   

@app.route("/paid/<int:index>", methods=["POST"])
def mark_paid(index):
    entries = load_khata()
    if 0 <= index < len(entries):
        entries[index]["status"] = "paid"
        save_khata(entries)
    return redirect(url_for("home"))

@app.route("/delete/<int:index>", methods=["POST"])
def delete_entry(index):  
    entries = load_khata()
    if 0 <= index < len(entries):
       entries.pop(index)
       save_khata(entries)
    return redirect(url_for("home")) 
@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit_entry(index):
    entries = load_khata()
    if not (0 <= index < len(entries)):
        return redirect(url_for("home"))

    if request.method == "POST":
        entries[index] = {
            "shop": request.form["shop"],
            "item": request.form["item"],
            "amount": int(request.form["amount"]),
            "category": request.form.get("category", "uncategorized"),
            "status": request.form["status"], "person": request.form.get("person", "Me"),
            "date": request.form["date"]
        }
        save_khata(entries)
        return redirect(url_for("home"))

    return render_template("edit.html", entry=entries[index], index=index)       
@app.route("/budget", methods=["POST"])
def set_budget():
    person = request.form.get("person", "Me")
    amount = int(request.form["budget"])
    budgets = load_budget()
    budgets[person] = amount
    save_budget(budgets)
    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True)    