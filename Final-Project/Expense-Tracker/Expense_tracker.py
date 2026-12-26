
import csv
import os
from datetime import date
from abc import ABC, abstractmethod


# Abstract Class
class Transaction(ABC):

    def __init__(self, amount, category, description):
        self.__amount = amount  # Encapsulation
        self.category = category
        self.description = description
        self.date = str(date.today())

    @property
    def amount(self):
        return self.__amount

    @abstractmethod
    def get_type(self):
        pass

    def display(self):
        return (
            f"{self.date} | {self.get_type()} | "
            f"{self.category} | Rs.{self.amount:.2f} | "
            f"{self.description}"
        )


# Inheritance
class Expense(Transaction):

    def get_type(self):
        return "Expense"


class Income(Transaction):

    def get_type(self):
        return "Income"


# Expense Tracker Class
class ExpenseTracker:

    def __init__(self):
        self.transactions = []
        self.filename = "transactions.csv"
        self.load_data()

    # File Handling
    def save_data(self):
        try:
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)

                writer.writerow([
                    "Type", "Amount", "Category",
                    "Description", "Date"
                ])

                for transaction in self.transactions:
                    writer.writerow([
                        transaction.get_type(),
                        transaction.amount,
                        transaction.category,
                        transaction.description,
                        transaction.date
                    ])

        except IOError:
            print("Error saving data!")

    # Load data from CSV
    def load_data(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    amount = float(row["Amount"])
                    category = row["Category"]
                    description = row["Description"]

                    if row["Type"] == "Expense":
                        transaction = Expense(
                            amount, category, description
                        )
                    elif row["Type"] == "Income":
                        transaction = Income(
                            amount, category, description
                        )
                    else:
                        continue

                    transaction.date = row["Date"]
                    self.transactions.append(transaction)

        except (ValueError, KeyError, IOError):
            print("Error loading data!")

    # Add transaction
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.save_data()
        print("Transaction added successfully!")

    # View transactions
    def view_transactions(self):
        if not self.transactions:
            print("No transactions available.")
            return

        print("\n--- Transaction History ---")

        for index, transaction in enumerate(
            self.transactions, start=1
        ):
            print(f"{index}. {transaction.display()}")

    # Calculate summary
    def show_summary(self):
        total_income = 0
        total_expense = 0

        for transaction in self.transactions:
            if transaction.get_type() == "Income":
                total_income += transaction.amount
            else:
                total_expense += transaction.amount

        balance = total_income - total_expense

        print("\n--- Financial Summary ---")
        print(f"Total Income   : Rs.{total_income:.2f}")
        print(f"Total Expenses : Rs.{total_expense:.2f}")
        print(f"Balance        : Rs.{balance:.2f}")

    # Delete transaction
    def delete_transaction(self):
        self.view_transactions()

        if not self.transactions:
            return

        try:
            index = int(input("Enter transaction number to delete: "))

            if 1 <= index <= len(self.transactions):
                self.transactions.pop(index - 1)
                self.save_data()
                print("Transaction deleted successfully!")
            else:
                print("Invalid transaction number.")

        except ValueError:
            print("Please enter a valid number.")

    # Main menu
    def menu(self):

        while True:

            print("\n===== EXPENSE TRACKER =====")
            print("1. Add Expense")
            print("2. Add Income")
            print("3. View Transactions")
            print("4. Financial Summary")
            print("5. Delete Transaction")
            print("6. Exit")

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    self.add_record("Expense")

                elif choice == 2:
                    self.add_record("Income")

                elif choice == 3:
                    self.view_transactions()

                elif choice == 4:
                    self.show_summary()

                elif choice == 5:
                    self.delete_transaction()

                elif choice == 6:
                    print("Thank you for using Expense Tracker!")
                    break

                else:
                    print("Invalid choice. Try again.")

            except ValueError:
                print("Please enter a valid menu number.")

    # Function to add expense or income
    def add_record(self, record_type):

        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

            category = input("Enter category: ")
            description = input("Enter description: ")

            if record_type == "Expense":
                transaction = Expense(
                    amount, category, description
                )
            else:
                transaction = Income(
                    amount, category, description
                )

            self.add_transaction(transaction)

        except ValueError:
            print("Invalid amount. Please enter a number.")


# Main Program
if __name__ == "__main__":

    tracker = ExpenseTracker()
    tracker.menu()
