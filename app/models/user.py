from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    # NOTE: bumped from String(50) in the doc — bcrypt/argon2 hashes run ~60-100+ chars
    # and would get truncated at 50, silently breaking login.
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

    sales = relationship("Sale", back_populates="user")
