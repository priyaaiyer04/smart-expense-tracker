from fastapi import FastAPI, HTTPException
from src.models import Expense,ExpenseCreate
from src.storage import load_expenses, save_expenses
from typing import Optional
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Smart Expense Tracker API is running!"}

@app.post("/expenses")
def add_expense(expense: ExpenseCreate):
    expenses = load_expenses()

    new_id = len(expenses) + 1

    new_expense = {
        "id": new_id,
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": str(expense.date)
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    return new_expense
@app.get("/expenses")
def get_expenses(category: Optional[str] = None):
    expenses = load_expenses()

    if category:
        return [
            expense
            for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    return expenses

@app.get("/expenses/total")
def get_expenses_total(category:Optional[str]=None):
    expenses = load_expenses()
    if category:
        return {"category": category, "total":sum([i["amount"] for i in expenses if i["category"].lower()==category.lower()])}
    return {"total": sum([i["amount"] for i in expenses])}

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses=load_expenses()
    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            return {"message": "Expense deleted successfully"}
    
    raise HTTPException(status_code=404, detail="Expense not found")