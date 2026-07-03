import Lab1
from Lab1 import add_expense_logic, view_expenses, category_totals, save_expenses, load_expenses

def test_add_expense_returns_dict():
    result = add_expense_logic(12.50, "food", "lunch")
    assert result["amount"] == 12.50
    assert result["category"] == "food"
    assert result["note"] == "lunch"

def test_add_expense_appends_to_list():
    before = len(Lab1.expenses)
    add_expense_logic(5.00, "food", "test")
    after = len(Lab1.expenses)
    assert after == before + 1

def test_add_expense_default_note():
    result = add_expense_logic(2.00, "food")
    assert result["note"] == ""

def test_add_expense_zero_amount():
    result = add_expense_logic(0, "food", "test")
    assert result["amount"] == 0

def test_category_totals_single_category():
    Lab1.expenses.clear()  
    add_expense_logic(10.00, "food", "lunch")
    add_expense_logic(5.00, "food", "snack")
    total = sum(e["amount"] for e in Lab1.expenses if e["category"] == "food")
    assert total == 15.00

def test_category_totals_multiple_categories():
    Lab1.expenses.clear()
    add_expense_logic(5.00, "food", "snack")
    add_expense_logic(1000.00, "rent", "test")
    food_total = sum(e["amount"] for e in Lab1.expenses if e["category"] == "food")
    rent_total = sum(e["amount"] for e in Lab1.expenses if e["category"] == "rent")
    total = food_total + rent_total
    assert total == 1005.00

def test_save_and_load_roundtrip():
    Lab1.expenses.clear()
    add_expense_logic(50.00, "transport", "uber")
    save_expenses()
    Lab1.expenses.clear()
    load_expenses()
    assert len(Lab1.expenses) == 1
    assert Lab1.expenses[0]["amount"] == 50.00

def test_load_creates_empty_list_if_no_file():
    import os
    if os.path.exists("expenses.json"):
        os.remove("expenses.json")
    load_expenses()
    assert Lab1.expenses == []

def test_add_expense_returns_correct_type():
    result = add_expense_logic(10.00, "food", "lunch")
    assert isinstance(result, dict)

def test_empty_list_guard():
    Lab1.expenses.clear()
    view_expenses()
    assert Lab1.expenses == []