from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

expensetracker = []

class Expense(BaseModel):
    expense_name: str
    expense_type: str
    expense_description: str
    expense_price: float
    expense_payment_type: str


@app.post("/AddExpense/")
def add_expense(expense: Expense):

    expense_data = expense.dict()
    expense_data["expense_id"] = len(expensetracker) + 1

    expensetracker.append(expense_data)

    return {
        "msg": "Expense added successfully",
        "data": expensetracker
    }

@app.get("/GetExpense/")
def get_expense():

    return {
        "msg": "All expenses retrieved",
        "data": expensetracker
    }

@app.get("/GetExpense/{expense_id}")
def get_expense_by_id(expense_id: int):

    for expense in expensetracker:
        if expense["expense_id"] == expense_id:
            return {
                "msg": "Expense found",
                "data": expense
            }

    return {
        "msg": "Expense not found"
    }

@app.put("/UpdateExpense/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense):

    for expense in expensetracker:
        if expense["expense_id"] == expense_id:

            expense["expense_name"] = updated_expense.expense_name
            expense["expense_type"] = updated_expense.expense_type
            expense["expense_description"] = updated_expense.expense_description
            expense["expense_price"] = updated_expense.expense_price
            expense["expense_payment_type"] = updated_expense.expense_payment_type

            return {
                "msg": "Expense updated successfully",
                "data": expense
            }

    return {
        "msg": "Expense not found"
    }


@app.delete("/DeleteExpense/{expense_id}")
def delete_expense(expense_id: int):

    for expense in expensetracker:
        if expense["expense_id"] == expense_id:

            expensetracker.remove(expense)

            return {
                "msg": "Expense deleted successfully"
            }

    return {
        "msg": "Expense not found"
    }



@app.delete("/DeleteAllExpenses/")
def delete_all_expenses():

    expensetracker.clear()

    return {
        "msg": "All expenses deleted successfully",
        "data": expensetracker
    }




