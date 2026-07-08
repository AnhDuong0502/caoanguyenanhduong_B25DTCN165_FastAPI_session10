from fastapi import FastAPI, status, HTTPException, Depends
from pydantic import BaseModel
from schema import CreateInventoryRequest
from model import InventoryModel
from database import Base, engine, get_db
from inventoryService import create_inventory
from sqlalchemy.orm import Session


class inventory_response(BaseModel):
    id: int
    warehouse_code: str
    location: str


app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post(
    "//inventories",
    response_model=inventory_response,
    status_code=status.HTTP_201_CREATED,
)
def add_inventory(inventory: CreateInventoryRequest, db: Session = Depends(get_db)):
    check = create_inventory(inventory, db)
    if check:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng",
        )

    return check
