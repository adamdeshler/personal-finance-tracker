import csv
from datetime import date

def main():
    while True:
        print("\n===== Personal Finance Tracker =====")
        print("1. Add Transaction")
        print("2. View Summary")
        print("3. View All Transactions")
        print("4. Exit")

        choice = input("\nChoose (1-4): ").strip()

        if choice == "1":
            add_transaction()
        elif choice == "2":
            transactions = load_transactions()
            summarize(transactions)
        elif choice == "3":
            transactions = load_transactions()
            if not transactions:
                print("\nNo transactions yet.")
            else:
                print("\n===== All Transactions =====")
                for t in transactions:
                    print(t)
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice — please enter 1, 2, 3, or 4")


class Transaction:
    def __init__(self, date, category, amount, description):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.description = description

    def __str__(self):
        return f"{self.date} | {self.category} | ${self.amount:.2f} | {self.description}"


def add_transaction():
    print("\nAdd New Transaction")
    print("-------------------")

    # get date
    transaction_date = input("Date (YYYY-MM-DD) or press Enter for today: ").strip()
    if transaction_date == "":
        transaction_date = str(date.today())

    # get category
    print("\nCategories:")
    print("1. Income")
    print("2. Housing")
    print("3. Food")
    print("4. Transport")
    print("5. Entertainment")
    print("6. Other")

    categories = {
        "1": "Income",
        "2": "Housing",
        "3": "Food",
        "4": "Transport",
        "5": "Entertainment",
        "6": "Other"
    }

    while True:
        choice = input("Choose category (1-6): ").strip()
        if choice in categories:
            category = categories[choice]
            break

    # get amount
    while True:
        try:
            amount = float(input("Amount: $").strip())
            break
        except ValueError:
            print("Please enter a valid number")

    # get description
    description = input("Description: ").strip()

    # create transaction and save to CSV
    t = Transaction(transaction_date, category, amount, description)

    with open("transactions.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([t.date, t.category, t.amount, t.description])

    print(f"\nTransaction added: {t}")

def load_transactions():
    transactions = []
    try:
        with open("transactions.csv") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:  # skip empty rows
                    t = Transaction(row[0], row[1], row[2], row[3])
                    transactions.append(t)
    except FileNotFoundError:
        pass  # no transactions yet, return empty list
    return transactions


def summarize(transactions):
    if not transactions:
        print("\nNo transactions found.")
        return

    total_income = 0
    total_expenses = 0
    by_category = {}

    for t in transactions:
        if t.category == "Income":
            total_income += t.amount
        else:
            total_expenses += t.amount
            if t.category not in by_category:
                by_category[t.category] = 0
            by_category[t.category] += t.amount

    net_savings = total_income - total_expenses
    savings_rate = (net_savings / total_income * 100) if total_income > 0 else 0

    print("\n========== FINANCIAL SUMMARY ==========")
    print(f"Total Income:    ${total_income:,.2f}")
    print(f"Total Expenses:  ${total_expenses:,.2f}")
    print(f"Net Savings:     ${net_savings:,.2f}")
    print(f"Savings Rate:    {savings_rate:.1f}%")
    print("\n--- Expenses by Category ---")
    for category, amount in sorted(by_category.items()):
        print(f"{category:<15} ${amount:,.2f}")
    print("=======================================")


if __name__ == "__main__":
    main()