#!/usr/bin/env python3
"""
Seed the database with sample expenses to practice API calls against.

Usage:
    python seed_data.py
"""
from datetime import date

from database import Expense, SessionLocal, init_db

SAMPLE_EXPENSES = [
    {"description": "Coffee", "amount": 4.50, "date": date(2026, 7, 1)},
    {"description": "Groceries", "amount": 62.13, "date": date(2026, 7, 3)},
    {"description": "Gas", "amount": 38.40, "date": date(2026, 7, 5)},
    {"description": "Netflix subscription", "amount": 15.49, "date": date(2026, 7, 6)},
    {"description": "Lunch with friends", "amount": 24.75, "date": date(2026, 7, 9)},
    {"description": "Electric bill", "amount": 88.20, "date": date(2026, 7, 10)},
    {"description": "Gym membership", "amount": 30.00, "date": date(2026, 7, 12)},
    {"description": "Book purchase", "amount": 18.99, "date": date(2026, 7, 15)},
    {"description": "Uber ride", "amount": 12.60, "date": date(2026, 7, 17)},
    {"description": "Coffee", "amount": 4.75, "date": date(2026, 7, 18)},
]


def seed() -> None:
    init_db()
    db = SessionLocal()
    try:
        if db.query(Expense).count() > 0:
            print("Expenses table already has data, skipping seed.")
            return
        db.bulk_insert_mappings(Expense, SAMPLE_EXPENSES)
        db.commit()
        print(f"Inserted {len(SAMPLE_EXPENSES)} sample expenses.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
