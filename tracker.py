# Project: Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Danica Fay E. Mina
# Description: Saves expenses to a file and checks user input.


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
    print("Made by: Danica Fay E. Mina  |  Installment 7")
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


def ask_number(prompt):
    """Ask until the user enters a number and return it as a float."""
    while True:
        try:
            number = float(input(prompt).strip())
            if -float("inf") < number < float("inf"):
                return number
        except ValueError:
            pass
        print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read saved records, skipping blank or incomplete lines."""
    expenses = []
    try:
        with open("expenses.csv", "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                try:
                    item, amount, category = line.strip().split(",")
                    amount = float(amount)
                except ValueError:
                    continue
                expenses.append({"item": item, "amount": amount, "category": category})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite the file with one line for each expense."""
    with open("expenses.csv", "w", encoding="utf-8") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]
            file.write(f"{item},{amount},{category}\n")


def add_expense(expenses):
    """Ask for an expense and add it to the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}\n")
    save_expenses(expenses)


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
        print(f"  {count}. {item} ({category}):\t${amount:.2f}")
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
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        over_amount = total - budget
        print(f"  Over budget by ${over_amount:.2f}!")
    elif total > (0.90 * budget):
        careful_left = budget - total
        print(f"  Careful: only ${careful_left:.2f} left.")
    else:
        left = budget - total
        print(f"  Within budget. ${left:.2f} left.")
    print()


def main():
    """Set up the tracker and repeat the menu until the user exits."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!\n")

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
            print("  Please choose 1, 2, 3 or 4.\n")


main()
