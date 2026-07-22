import httpx
import pytest

BASE_URL = "http://127.0.0.1:8000"

def get_token():
    response = httpx.post(f"{BASE_URL}/token", data={
        "username": "demo",
        "password": "demo123"
    })
    return response.json()["access_token"]

def test_login_success():
    response = httpx.post(f"{BASE_URL}/token", data={
        "username": "demo",
        "password": "demo123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password():
    response = httpx.post(f"{BASE_URL}/token", data={
        "username": "demo",
        "password": "wrong"
    })
    assert response.status_code == 401

def test_get_expenses_authenticated():
    headers = {"Authorization": f"Bearer {get_token()}"}
    response = httpx.get(f"{BASE_URL}/expenses", headers=headers)

    assert response.status_code == 200

def test_get_expenses_no_token():
    response = httpx.get(f"{BASE_URL}/expenses")   

    assert response.status_code == 401

def test_create_expense():
    headers = {"Authorization": f"Bearer {get_token()}"}
    body = {
        "description": "Test coffee",
        "amount": 4.50,
        "date": "2026-07-22"
    }
    response = httpx.post(f"{BASE_URL}/expenses", json=body, headers=headers)
    assert response.status_code == 201
    assert "id" in response.json()

def test_create_expense_no_token():
    body = {
        "description": "Test coffee",
        "amount": 4.50,
        "date": "2026-07-22"
    }
    response = httpx.post(f"{BASE_URL}/expenses", json=body)
    assert response.status_code == 401
    
def test_create_expense_missing_field():
    headers = {"Authorization": f"Bearer {get_token()}"}
    body = {
        "description": "missing amount",
    }
    response = httpx.post(f"{BASE_URL}/expenses", json=body, headers=headers)
    assert response.status_code == 422
    

def test_update_expense():
    headers = {"Authorization": f"Bearer {get_token()}"}
    body = {"description": "To update", "amount": 5.00, "date": "2026-07-22"}
    create = httpx.post(f"{BASE_URL}/expenses", json=body, headers=headers)
    expense_id = create.json()["id"]
    
    updated_body = {"description": "Updated", "amount": 10.00, "date": "2026-07-22"}
    response = httpx.put(f"{BASE_URL}/expenses/{expense_id}", json=updated_body, headers=headers)
    assert response.status_code == 200

def test_delete_expense():
    headers = {"Authorization": f"Bearer {get_token()}"}
    body = {"description": "To delete", "amount": 3.00, "date": "2026-07-22"}
    create = httpx.post(f"{BASE_URL}/expenses", json=body, headers=headers)
    expense_id = create.json()["id"]
    
    response = httpx.delete(f"{BASE_URL}/expenses/{expense_id}", headers=headers)
    assert response.status_code == 200

def test_update_missing_expense():
    headers = {"Authorization": f"Bearer {get_token()}"}
    body = {
        "description": "Updated coffee",
        "amount": 6.00,
        "date": "2026-07-22"
    }
    response = httpx.put(f"{BASE_URL}/expenses/9999", json=body, headers=headers)
    assert response.status_code == 404
   




