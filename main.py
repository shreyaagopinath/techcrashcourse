from datetime import date

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlalchemy.orm import Session

from auth import authenticate_user, create_access_token, get_current_user
from database import Expense, get_db, init_db

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Expense Tracker")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup() -> None:
    init_db()


class ExpenseIn(BaseModel):
    description: str
    amount: float
    date: date


class ExpenseOut(ExpenseIn):
    id: int

    class Config:
        from_attributes = True


@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if not authenticate_user(form_data.username, form_data.password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    token = create_access_token(form_data.username)
    return {"access_token": token, "token_type": "bearer"}


@app.get("/expenses", response_model=list[ExpenseOut])
def list_expenses(
    db: Session = Depends(get_db), user: str = Depends(get_current_user)
):
    return db.query(Expense).all()


@app.post("/expenses", response_model=ExpenseOut, status_code=201)
def create_expense(
    expense: ExpenseIn,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):
    db_expense = Expense(**expense.model_dump())
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense


@app.put("/expenses/{expense_id}", response_model=ExpenseOut)
def update_expense(
    expense_id: int,
    expense: ExpenseIn,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):
    db_expense = db.get(Expense, expense_id)
    if db_expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    for field, value in expense.model_dump().items():
        setattr(db_expense, field, value)
    db.commit()
    db.refresh(db_expense)
    return db_expense


@app.delete("/expenses/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):
    db_expense = db.get(Expense, expense_id)
    if db_expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    db.delete(db_expense)
    db.commit()
    return {"deleted": expense_id}
