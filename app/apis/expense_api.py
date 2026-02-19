from fastapi import APIRouter
from app.schemas.expense_schemas import ExpenseCreate, ExpenseResponse, ExpenseUpdate 
from app.dependencies import DBDep, CurrentUserDep
from app.services import expense_service

router = APIRouter()

@router.post("/expenses", response_model=ExpenseResponse)
def create_expense(data: ExpenseCreate, db: DBDep, user: CurrentUserDep):
    return expense_service.handle_create(data, user, db)

@router.get("/expenses", response_model=list[ExpenseResponse])
def get_expenses(db: DBDep, user: CurrentUserDep):
    return expense_service.handle_get_all(user, db)


@router.patch("/expenses/{expense_id}", response_model=ExpenseResponse)
def update_expense(expense_id: int, data: ExpenseUpdate, db: DBDep, user: CurrentUserDep):
    return expense_service.handle_update(expense_id, data, user, db)

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int, db: DBDep, user: CurrentUserDep):
    return expense_service.handle_delete(expense_id, user, db)