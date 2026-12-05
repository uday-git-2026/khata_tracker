# Khata Tracker CLI

A simple Python command-line application to track daily expenses, monthly tabs, and unpaid balances, with persistent local JSON storage.

## Features
- **Add New Entry:** Log new items and amounts to your khata.
- **View Full Khata:** Display all recorded entries.
- **Unpaid Report:** Filter and view all currently unpaid items.
- **Total Spent:** Calculate your overall spending.
- **Mark as Paid:** Update unpaid entries once settled.
- **Delete Entry:** Remove entries by item name.
- **Persistent Storage:** Automatically saves and loads data using `khata_data.json`.

## Tech Stack
- Python 3
- JSON (built-in module for data persistence)

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/uday-git-2026/khata_tracker.git](https://github.com/uday-git-2026/khata_tracker.git)
Navigate into the folder and run the script:

Bash
cd khata_tracker
python khata_tracker.py
