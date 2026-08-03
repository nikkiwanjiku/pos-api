from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.schemas.payment import PaymentCreate


def get_all(db: Session):
    return db.query(Payment).all()


def get_by_id(db: Session, payment_id: int):
    return db.query(Payment).filter(Payment.id == payment_id).first()


def create(db: Session, data: PaymentCreate):
    payment = Payment(**data.model_dump())
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


def update(db: Session, payment: Payment, fields: dict):
    for field, value in fields.items():
        setattr(payment, field, value)
    db.commit()
    db.refresh(payment)
    return payment


def delete(db: Session, payment: Payment):
    db.delete(payment)
    db.commit()
