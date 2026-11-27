# PERSONAL EXPENSE TRACKER

# List to store all expenses
expenses = []

# Function to add an expense
def add_expense():
    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter expense category: ")
        description = input("Enter expense description: ")

        # Dictionary to store expense details
        expense = {
            "amount": amount,
            "category": category,
            "description": description
        }

        expenses.append(expense)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid input! Please enter a valid amount.")


# Function to display all expenses
def view_expenses():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n----- ALL EXPENSES -----")

    for i, expense in enumerate(expenses, start=1):
        print(f"\nExpense {i}")
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])


# Function to calculate total expenses
def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal Expenses: Rs.", total)


# Function to show category-wise expenses
def category_expenses():
    if not expenses:
        print("\nNo expenses available.")
        return

    category_total = {}

    for expense in expenses:
        category = expense["category"]

        if category in category_total:
            category_total[category] += expense["amount"]
        else:
            category_total[category] = expense["amount"]

    print("\n----- CATEGORY-WISE EXPENSES -----")

    for category, amount in category_total.items():
        print(category, ": Rs.", amount)


# Main program
def main():

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Expenses")
        print("4. Category-wise Expenses")
        print("5. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                add_expense()

            elif choice == 2:
                view_expenses()

            elif choice == 3:
                total_expenses()

            elif choice == 4:
                category_expenses()

            elif choice == 5:
                print("Thank you for using Expense Tracker!")
                break

            else:
                print("Invalid choice! Please select between 1 and 5.")

        except ValueError:
            print("Invalid input! Please enter a number.")


# Run the program
main()
expense = {
    "amount": 500,
    "category": "Food",
    "description": "Lunch"
}
try:
    amount = float(input("Enter amount: "))

except ValueError:
    print("Please enter a valid number!")
