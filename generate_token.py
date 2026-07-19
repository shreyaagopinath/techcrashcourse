#!/usr/bin/env python3
"""
Script 1: log in against the running API and print a JWT.

Usage:
    python generate_token.py > token.txt
    python call_database.py "$(cat token.txt)"
"""
import sys

import requests

API_URL = "http://127.0.0.1:8000"
DEMO_USERNAME = "demo"
DEMO_PASSWORD = "demo123"


def get_token() -> str:
    response = requests.post(
        f"{API_URL}/token",
        data={"username": DEMO_USERNAME, "password": DEMO_PASSWORD},
    )
    response.raise_for_status()
    return response.json()["access_token"]


if __name__ == "__main__":
    try:
        token = get_token()
    except requests.exceptions.RequestException as e:
        print(f"Failed to get token: {e}", file=sys.stderr)
        sys.exit(1)

    print(token)
