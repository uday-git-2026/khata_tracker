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
            return json.load(file).get("budget", 0)
    return 0

def save_budget(amount):
    with open(BUDGET_FILE, "w") as file:
        json.dump({"budget": amount}, file)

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
            "date": request.form["date"]
        }
        entries.append(entry)
        save_khata(entries)
        return redirect(url_for("home"))
    
    selected_month = request.args.get("month", "")
    selected_year = request.args.get("year", "")
    selected_category = request.args.get("category", "")

    filtered = [
    (i, entry) for i, entry in enumerate(entries)
    if (not selected_month or entry.get("date", "").startswith(selected_month))
    and (not selected_year or entry.get("date", "").startswith(selected_year))
    and (not selected_category or entry.get("category", "") == selected_category)
] 
    total = sum(entry["amount"] for _, entry in filtered)
    total_unpaid = sum(entry["amount"] for _, entry in filtered if entry.get("status") == "unpaid")
    budget = load_budget()
    remaining = budget - total
    category_totals = {}
    for _, entry in filtered:
        cat = entry.get("category", "uncategorized")
        category_totals[cat] = category_totals.get(cat, 0) + entry["amount"]
    return render_template("index.html", entries=filtered, total=total, total_unpaid=total_unpaid, selected_month=selected_month, budget=budget, remaining=remaining, category_totals=category_totals, selected_year=selected_year, selected_category=selected_category )

   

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
            "status": request.form["status"],
            "date": request.form["date"]
        }
        save_khata(entries)
        return redirect(url_for("home"))

    return render_template("edit.html", entry=entries[index], index=index)       
@app.route("/budget", methods=["POST"])
def set_budget():
    amount = int(request.form["budget"])
    save_budget(amount)
    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True)    