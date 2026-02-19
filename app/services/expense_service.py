from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.models import Expense
from app.schemas.expense_schemas import ExpenseCreate,ExpenseResponse,ExpenseUpdate
from app.schemas.auth_schemas import LoggedInUser
from fastapi import HTTPException

def handle_create(data: ExpenseCreate, current_user: LoggedInUser, db: Session):
    expense = Expense(**data.model_dump(), owner_id=current_user.user_id)
    db.add(expense)
    db.commit()
    return expense

def handle_get_all(current_user: LoggedInUser, db: Session):
    query = select(Expense).where(Expense.owner_id == current_user.user_id)
    return db.execute(query).scalars().all()

from fastapi import HTTPException

# (Patch)
def handle_update(expense_id: int, data: ExpenseUpdate, user: LoggedInUser, db: Session):
    query = select(Expense).where(Expense.id == expense_id, Expense.owner_id == user.user_id)
    expense = db.execute(query).scalar_one_or_none()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    if data.title is not None:
        expense.title = data.title
        
    if data.amount is not None:
        expense.amount = data.amount
        
    if data.category is not None:
        expense.category = data.category
    db.commit()
    db.refresh(expense)
    return expense

# (Delete)
def handle_delete(expense_id: int, user: LoggedInUser, db: Session):
    query = select(Expense).where(Expense.id == expense_id, Expense.owner_id == user.user_id)
    expense = db.execute(query).scalar_one_or_none()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(expense)
    db.commit()
    return {"message": "Successfully deleted"}