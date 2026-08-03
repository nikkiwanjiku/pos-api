from sqlalchemy.orm import Session

from app.models.sale import Sale
from app.schemas.sale import SaleCreate, SaleUpdate


def get_all(db: Session):
    return db.query(Sale).all()


def get_by_id(db: Session, sale_id: int):
    return db.query(Sale).filter(Sale.id == sale_id).first()


def create(db: Session, data: SaleCreate):
    sale = Sale(**data.model_dump())
    db.add(sale)
    db.commit()
    db.refresh(sale)
    return sale


def update(db: Session, sale: Sale, data: SaleUpdate):
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(sale, field, value)
    db.commit()
    db.refresh(sale)
    return sale


def delete(db: Session, sale: Sale):
    db.delete(sale)
    db.commit()
