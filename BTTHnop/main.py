from fastapi import FastAPI, status, HTTPException, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from pydantic import BaseModel
from database import Base, engine, get_db
from model import ShipmentModel
from ecommerce_db_service import register, get_all_shipment
from schema import Shipment_create
# có thể làm kiểu này hoặc import bằng tay


# chỉ cần so sánh 1 cái thôi nên để basemodel 1 cái thôi, có thể cho thêm 2 cái kia nữa để tạo


# cho người dùng em dữ liệu đầu ra
class Shipment_respone(BaseModel):
    id: int
    tracking_number: str
    status: str


# câu lenenhj đẻ nó tạo bảng đây
Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/shipments", response_model=Shipment_respone, status_code=status.HTTP_201_CREATED
)
# Depends cái này là tạo phiên và đóng phiên
def add_shipment(ship: Shipment_create, db: Session = Depends(get_db)):
    check = register(ship, db)
    # ship ở đây để nó nhận request body Shipment_create mà người dùng nhập vào hàm register để tạo còn db khởi tạo phiên mới
    if check == 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Mã bị trùng"
        )
    return check


@app.get(
    "/shipmentsall",
    response_model=list[Shipment_respone],
    status_code=status.HTTP_200_OK,
)
# list[Shipment_respone] nghĩa là tạo 1 list và thêm ob ở result vô
def get_all(db: Session = Depends(get_db)):
    result = get_all_shipment(db)
    return {
        "message": "Lấy danh sách thành công",
        "data": result,
    }
