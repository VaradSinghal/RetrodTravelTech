"""
Student Expense Tracker
------------------------
A simple command-line tool to track daily expenses (UPI payments, canteen
bills, recharges, travel, etc.) without needing internet or any app.

Run it with:  python expense_tracker.py
"""

from datetime import datetime

# ---------------------------------------------------------------------------
# Data storage: a simple list of dictionaries (no database needed)
# ---------------------------------------------------------------------------
expenses = []

# A few sample expenses so reviewers see output immediately
expenses.append({"date": "2026-06-01", "amount": 50.0, "category": "food"})
expenses.append({"date": "2026-06-03", "amount": 120.0, "category": "travel"})
expenses.append({"date": "2026-06-05", "amount": 199.0, "category": "recharge"})

# Monthly budget (bonus feature). 0 means "not set".
monthly_budget = 0.0

VALID_CATEGORIES = ["food", "travel", "recharge", "other"]


# ---------------------------------------------------------------------------
# Core functions
# ---------------------------------------------------------------------------
def add_expense():
    """Ask the user for date, amount, category and store it."""
    date_str = input("Enter date (YYYY-MM-DD), or press Enter for today: ").strip()
    if date_str == "":
        date_str = datetime.now().strftime("%Y-%m-%d")
    else:
        # Validate date format; if invalid, fall back to today's date
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Using today's date instead.")
            date_str = datetime.now().strftime("%Y-%m-%d")

    # Validate amount
    while True:
        amount_str = input("Enter amount (Rs.): ").strip()
        try:
            amount = float(amount_str)
            if amount < 0:
                print("Amount cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Category
    print(f"Categories: {', '.join(VALID_CATEGORIES)}")
    category = input("Enter category: ").strip().lower()
    if category not in VALID_CATEGORIES:
        print(f"Unknown category '{category}', saving it under 'other'.")
        category = "other"

    expenses.append({"date": date_str, "amount": amount, "category": category})
    print("Expense added successfully!\n")

    check_budget()


def view_expenses():
    """Print all expenses in a simple table."""
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n{:<5} {:<12} {:>10} {:<10}".format("No.", "Date", "Amount", "Category"))
    print("-" * 40)
    for i, exp in enumerate(expenses, start=1):
        print("{:<5} {:<12} {:>10.2f} {:<10}".format(
            i, exp["date"], exp["amount"], exp["category"]
        ))
    print("-" * 40)
    print()


def total_spent():
    """Return and display the total amount spent."""
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total spent so far: Rs. {total:.2f}\n")
    return total


def highest_spending_category():
    """Find and display the category with the highest total spending."""
    if not expenses:
        print("No expenses recorded yet.\n")
        return None

    category_totals = {}
    for exp in expenses:
        category_totals[exp["category"]] = category_totals.get(exp["category"], 0) + exp["amount"]

    top_category = max(category_totals, key=category_totals.get)
    print("Spending by category:")
    for cat, amt in category_totals.items():
        print(f"  {cat:<10}: Rs. {amt:.2f}")
    print(f"\nHighest spending category: '{top_category}' (Rs. {category_totals[top_category]:.2f})\n")
    return top_category


def set_budget():
    """Set (or update) the monthly budget."""
    global monthly_budget
    while True:
        budget_str = input("Enter your monthly budget (Rs.): ").strip()
        try:
            value = float(budget_str)
            if value < 0:
                print("Budget cannot be negative. Try again.")
                continue
            monthly_budget = value
            print(f"Monthly budget set to Rs. {monthly_budget:.2f}\n")
            break
        except ValueError:
            print("Please enter a valid number.")

    check_budget()


def check_budget():
    """Warn the user if total spending crosses the monthly budget."""
    if monthly_budget <= 0:
        return  # No budget set, nothing to check

    total = sum(exp["amount"] for exp in expenses)
    if total > monthly_budget:
        over = total - monthly_budget
        print(f"WARNING: You have exceeded your monthly budget of Rs. {monthly_budget:.2f} "
              f"by Rs. {over:.2f}!\n")
    else:
        remaining = monthly_budget - total
        print(f"You have Rs. {remaining:.2f} left out of your Rs. {monthly_budget:.2f} budget.\n")


# ---------------------------------------------------------------------------
# Menu / main loop
# ---------------------------------------------------------------------------
def print_menu():
    print("=" * 40)
    print("       STUDENT EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. See total amount spent")
    print("4. See highest spending category")
    print("5. Set / view monthly budget")
    print("6. Exit")
    print("=" * 40)


def main():
    print("Welcome! A few sample expenses are already loaded so you can")
    print("see how the tracker works.\n")

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":   
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_spent()
        elif choice == "4":
            highest_spending_category()
        elif choice == "5":
            set_budget()
        elif choice == "6":
            print("Thanks for using the Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.\n")


if __name__ == "__main__":
    main()