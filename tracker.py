# Project: Expense Tracker - Installment 6
# Author: Franz Gerald P. Beco
# Description: Expense tracker refactored so every job is a function.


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
    print("Made by: Franz Gerald P. Beco | Installment 6")
    print("=" * 40)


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


def add_expense(expenses):
    """Prompt for an expense, add it to the list, and print its size verdict."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))


def show_expenses(expenses):
    """Print all recorded expenses as a numbered list."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    n = 1
    for expense in expenses:
        print(f"{n}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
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
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax}")
    print(f"Grand total:\t${total}")

    if total > budget:
        print(f"Over budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${budget - total} left.")
    else:
        print(f"Within budget. ${budget - total} left.")


def main():
    """Run the main expense tracker program."""
    print_banner()
    expenses = []
    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")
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
