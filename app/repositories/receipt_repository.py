from sqlalchemy.orm import Session

from app.models.receipt import Receipt
from app.schemas.receipt import ReceiptCreate


def get_all(db: Session):
    return db.query(Receipt).all()


def get_by_id(db: Session, receipt_id: int):
    return db.query(Receipt).filter(Receipt.id == receipt_id).first()


def get_by_sale(db: Session, sale_id: int):
    return db.query(Receipt).filter(Receipt.sale_id == sale_id).first()


def create(db: Session, data: ReceiptCreate):
    receipt = Receipt(**data.model_dump())
    db.add(receipt)
    db.commit()
    db.refresh(receipt)
    return receipt


def delete(db: Session, receipt: Receipt):
    db.delete(receipt)
    db.commit()
