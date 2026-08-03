from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate


def get_all(db: Session):
    return db.query(Customer).all()


def get_by_id(db: Session, customer_id: int):
    return db.query(Customer).filter(Customer.id == customer_id).first()


def get_by_email(db: Session, email: str):
    return db.query(Customer).filter(Customer.email == email).first()


def create(db: Session, data: CustomerCreate):
    customer = Customer(**data.model_dump())
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


def update(db: Session, customer: Customer, data: CustomerUpdate):
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(customer, field, value)
    db.commit()
    db.refresh(customer)
    return customer


def delete(db: Session, customer: Customer):
    db.delete(customer)
    db.commit()
