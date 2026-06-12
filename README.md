# Student Expense Tracker

A simple command-line tool that helps students track daily expenses (food, travel, recharge, other) without needing internet or any app.

## What it does
- Add an expense with date, amount, and category
- View all recorded expenses in a table
- See total amount spent
- See which category has the highest spending
- Set a monthly budget and get a warning when spending crosses it
- Comes pre-loaded with 3 sample expenses so you can see output immediately

## How to run
```
python expense_tracker.py
```
Then choose an option (1-6) from the on-screen menu.

## What I'd improve with more time
Add persistent storage (save to a CSV/JSON file) so expenses aren't lost when the program closes, since everything currently resets each session.