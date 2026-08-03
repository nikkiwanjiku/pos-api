from sqlalchemy.orm import Session

from app.models.sale_item import SaleItem
from app.schemas.sale_item import SaleItemCreate


def get_all(db: Session):
    return db.query(SaleItem).all()


def get_by_id(db: Session, sale_item_id: int):
    return db.query(SaleItem).filter(SaleItem.id == sale_item_id).first()


def get_by_sale(db: Session, sale_id: int):
    return db.query(SaleItem).filter(SaleItem.sale_id == sale_id).all()


def create(db: Session, data: SaleItemCreate):
    sale_item = SaleItem(**data.model_dump())
    db.add(sale_item)
    db.commit()
    db.refresh(sale_item)
    return sale_item


def update(db: Session, sale_item: SaleItem, fields: dict):
    for field, value in fields.items():
        setattr(sale_item, field, value)
    db.commit()
    db.refresh(sale_item)
    return sale_item


def delete(db: Session, sale_item: SaleItem):
    db.delete(sale_item)
    db.commit()
