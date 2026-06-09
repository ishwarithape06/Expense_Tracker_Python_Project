from datetime import datetime
from file_handler import load_data, save_data


class ExpenseManager:

    # ---------------- CONSTRUCTOR ----------------
    def __init__(self):

        self.data = load_data()

    # ---------------- ADD EXPENSE ----------------
    def add_expense(self):

        title = input("Enter expense title: ")

        category = input(
            "Enter category "
            "(Food, Travel, Shopping etc): "
        )

        amount = float(
            input("Enter amount: ")
        )

        expense_date = input(
            "Enter date (YYYY-MM-DD): "
        )

        payment_mode = input(
            "Enter payment mode "
            "(Cash/UPI/Card): "
        )

        expense = {

            "title": title,
            "category": category,
            "amount": amount,
            "date": expense_date,
            "payment_mode": payment_mode
        }

        self.data.append(expense)

        save_data(self.data)

        print("Expense added successfully!")

    # ---------------- VIEW ALL EXPENSES ----------------
    def view_expenses(self):

        if not self.data:

            print("No expenses found.")
            return

        print("\n------ ALL EXPENSES ------")

        for index, item in enumerate(
                self.data,
                start=1
        ):

            print(f"""
Expense {index}

Title         : {item['title']}
Category      : {item['category']}
Amount        : ₹{item['amount']}
Date          : {item['date']}
Payment Mode  : {item['payment_mode']}
""")

    # ---------------- SEARCH EXPENSE ----------------
    def search_expense(self):

        keyword = input(
            "Enter title or category: "
        ).lower()

        found = False

        for item in self.data:

            if (

                keyword in item["title"].lower()

                or

                keyword in item["category"].lower()
            ):

                found = True

                print(f"""
Title         : {item['title']}
Category      : {item['category']}
Amount        : ₹{item['amount']}
Date          : {item['date']}
Payment Mode  : {item['payment_mode']}
""")

        if not found:

            print("No matching expense found.")

    # ---------------- UPDATE EXPENSE ----------------
    def update_expense(self):

        title = input(
            "Enter expense title to update: "
        )

        for item in self.data:

            if item["title"].lower() == title.lower():

                new_amount = float(
                    input("Enter new amount: ")
                )

                item["amount"] = new_amount

                save_data(self.data)

                print(
                    "Expense updated successfully!"
                )

                return

        print("Expense not found.")

    # ---------------- DELETE EXPENSE ----------------
    def delete_expense(self):

        title = input(
            "Enter expense title to delete: "
        )

        for item in self.data:

            if item["title"].lower() == title.lower():

                self.data.remove(item)

                save_data(self.data)

                print(
                    "Expense deleted successfully!"
                )

                return

        print("Expense not found.")

    # ---------------- TODAY'S EXPENSE ----------------
    def todays_expense(self):

        today = datetime.today().date()

        found = False

        print("\n------ TODAY'S EXPENSES ------")

        for item in self.data:

            expense_date = datetime.strptime(
                item["date"],
                "%Y-%m-%d"
            ).date()

            if expense_date == today:

                found = True

                print(
                    f"{item['title']} : "
                    f"₹{item['amount']}"
                )

        if not found:

            print("No expenses for today.")

    # ---------------- MONTHLY EXPENSE ----------------
    def monthly_expense(self):

        current_month = datetime.today().month
        current_year = datetime.today().year

        total = 0

        for item in self.data:

            expense_date = datetime.strptime(
                item["date"],
                "%Y-%m-%d"
            )

            if (

                expense_date.month == current_month

                and

                expense_date.year == current_year
            ):

                total += item["amount"]

        print(
            f"Total Monthly Expense : ₹{total}"
        )

    # ---------------- CATEGORY WISE EXPENSE ----------------
    def category_expense(self):

        category = input(
            "Enter category: "
        ).lower()

        total = 0

        for item in self.data:

            if item["category"].lower() == category:

                total += item["amount"]

        print(
            f"Total {category} Expense : ₹{total}"
        )

    # ---------------- TOTAL EXPENSE ----------------
    def total_expense(self):

        total = 0

        for item in self.data:

            total += item["amount"]

        print(f"Total Expense : ₹{total}")

    # ---------------- HIGHEST EXPENSE ----------------
    def highest_expense(self):

        if not self.data:

            print("No expenses found.")
            return

        highest = max(
            self.data,
            key=lambda x: x["amount"]
        )

        print(f"""
Highest Expense

Title     : {highest['title']}
Category  : {highest['category']}
Amount    : ₹{highest['amount']}
""")

    # ---------------- BUDGET CHECK ----------------
    def budget_check(self):

        budget = float(
            input("Enter monthly budget: ")
        )

        total = 0

        current_month = datetime.today().month

        for item in self.data:

            expense_date = datetime.strptime(
                item["date"],
                "%Y-%m-%d"
            )

            if expense_date.month == current_month:

                total += item["amount"]

        remaining = budget - total

        print(f"Monthly Expense : ₹{total}")
        print(f"Remaining Budget : ₹{remaining}")

        if total > budget:

            print("⚠ Budget exceeded!")

    # ---------------- SUMMARY REPORT ----------------
    def summary_report(self):

        total = 0

        for item in self.data:

            total += item["amount"]

        print("\n------ EXPENSE SUMMARY ------")

        print(f"Total Transactions : {len(self.data)}")

        print(f"Total Expense      : ₹{total}")