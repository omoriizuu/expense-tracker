# Project: Expense Tracker - Installment 6: Every Job a Function
# Author: Danica Fay E. Mina
# Description: Uses functions to record expenses and check the budget.


def print_banner():
    """Print the expense tracker banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes...")
    print("=" * 40)


def print_menu():
    """Show the four menu choices."""
    print("MAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Say goodbye and print the project footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Danica Fay E. Mina  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for an expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}\n")


def show_expenses(expenses):
    """List each expense with its number and category."""
    if not expenses:
        print("  No expenses yet.")

    count = 0
    for expense in expenses:
        count += 1
        item = expense["item"]
        category = expense["category"]
        amount = expense["amount"]
        print(f"  {count}. {item} ({category}):\t${amount}")
    print()


def show_total(expenses, tax_percent, budget):
    """Show the spending totals and compare them with the budget."""
    subtotal = 0.0
    count = 0
    for expense in expenses:
        subtotal += expense["amount"]
        count += 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if total > budget:
        over_amount = total - budget
        print(f"  Over budget by ${over_amount}!")
    elif total > (0.90 * budget):
        careful_left = budget - total
        print(f"  Careful: only ${careful_left} left.")
    else:
        left = budget - total
        print(f"  Within budget. ${left} left.")
    print()


def main():
    """Set up the tracker and repeat the menu until the user exits."""
    print_banner()
    expenses = []
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!\n")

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
            print("  Please choose 1, 2, 3 or 4.\n")


main()
