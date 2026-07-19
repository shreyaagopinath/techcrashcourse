#!/usr/bin/env python3
"""
Script 2: take a JWT (produced by generate_token.py) and use it to call the
expense tracker API, which reads/writes to Postgres.

Usage:
    python call_database.py <jwt>
"""
import sys
from datetime import date

import requests

API_URL = "http://127.0.0.1:8000"


def call_database(token: str) -> None:
    headers = {"Authorization": f"Bearer {token}"}

    new_expense = {
        "description": "Coffee",
        "amount": 4.50,
        "date": date.today().isoformat(),
    }
    create_response = requests.post(
        f"{API_URL}/expenses", json=new_expense, headers=headers
    )
    create_response.raise_for_status()
    print("Created expense:", create_response.json())

    list_response = requests.get(f"{API_URL}/expenses", headers=headers)
    list_response.raise_for_status()
    print("All expenses:", list_response.json())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python call_database.py <jwt>", file=sys.stderr)
        sys.exit(1)

    try:
        call_database(sys.argv[1])
    except requests.exceptions.HTTPError as e:
        print(f"API call failed: {e}", file=sys.stderr)
        sys.exit(1)
