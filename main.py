from expense_manager import ExpenseManager


def main():

    expense = ExpenseManager()

    while True:

        print("""

========= DAILY & MONTHLY EXPENSE TRACKER =========

1. Add Expense
2. View All Expenses
3. Search Expense
4. Update Expense
5. Delete Expense
6. Show Today's Expenses
7. Show Monthly Expense
8. Show Category Wise Expense
9. Show Total Expense
10. Show Highest Expense
11. Budget Check
12. Summary Report
13. Exit

""")

        choice = input("Enter your choice: ")

        if choice == "1":

            expense.add_expense()

        elif choice == "2":

            expense.view_expenses()

        elif choice == "3":

            expense.search_expense()

        elif choice == "4":

            expense.update_expense()

        elif choice == "5":

            expense.delete_expense()

        elif choice == "6":

            expense.todays_expense()

        elif choice == "7":

            expense.monthly_expense()

        elif choice == "8":

            expense.category_expense()

        elif choice == "9":

            expense.total_expense()

        elif choice == "10":

            expense.highest_expense()

        elif choice == "11":

            expense.budget_check()

        elif choice == "12":

            expense.summary_report()

        elif choice == "13":

            print("Thank You!!! Exiting program...")
            break

        else:

            print("Invalid choice.")


# ---------------- RUN PROGRAM ----------------
main()