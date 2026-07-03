

import json

expenses = []

def add_expense_logic(amount: float, category: str, note: str = "") -> dict:
    expense = {"amount": amount, "category": category, "note": note}
    expenses.append(expense)
    return expense

def add_expense() -> dict:

    try:
        amount = float(input("please enter an amount"))
    except ValueError:
        print("please type in a number")
        return


    category = input("please enter a category")
    note = input("please enter any notes")

    expenses.append({"amount": amount, "category": category, "note": note})
    return {"amount": amount, "category": category, "note": note}
    
    
def view_expenses() -> None:
    if not expenses:
        print("no expenses yet")
        return
    for expense in expenses:
        print(f"${expense['amount']} | {expense['category']} | {expense['note']}")

def category_totals() -> None:

    totals = {expense["category"]: sum(e["amount"] for e in expenses if e["category"] == expense["category"]) for expense in expenses}
    
    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")

def save_expenses() -> None:
    with open("expenses.json", "w") as f:
        json.dump(expenses, f)

def load_expenses() -> None:
    global expenses
    try:
        with open("expenses.json", "r") as f:
            expenses = json.load(f)
    except FileNotFoundError:
        expenses = []

def main() -> None:
    load_expenses()

    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. Category totals")
        print("4. Save and quit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_totals()

        elif choice == "4":
            save_expenses()
            break
        
        else: 
            print("Invalid option")

if __name__ == "__main__":
    main()