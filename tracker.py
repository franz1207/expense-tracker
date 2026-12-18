# Project: Expense Tracker - Installment 7
# Author: Franz Gerald P. Beco
# Description: Expense tracker that remembers expenses in CSV and never crashes on bad input.


def print_banner():
    """Print the application banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\t\tKnow where your money goes.")
    print("-" * 40)


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the goodbye message and program footer."""
    print(f"\nGoodbye, {name}!")
    print("-" * 40)
    print("Made by: Franz Gerald P. Beco | Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Prompt repeatedly until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal and tax percentage."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a verdict message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def load_expenses():
    """Load saved expenses from expenses.csv if it exists."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                expenses.append({
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2],
                })
        print(f"Loaded {len(expenses)} saved expenses.")
        return expenses
    except FileNotFoundError:
        print("No saved expenses yet.")
        return []


def save_expenses(expenses):
    """Save all expenses to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Prompt for an expense, save it to expenses.csv, and print its size verdict."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(size_message(amount))


def show_expenses(expenses):
    """Print all recorded expenses as a numbered list."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    n = 1
    for expense in expenses:
        print(f"{n}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
        n = n + 1


def show_total(expenses, tax_percent, budget):
    """Compute and display expense totals and budget status."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal = subtotal + expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${budget - total:.2f} left.")
    else:
        print(f"Within budget. ${budget - total:.2f} left.")


def main():
    """Run the main expense tracker program."""
    print_banner()
    expenses = load_expenses()
    name = input("\nWhat's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()
