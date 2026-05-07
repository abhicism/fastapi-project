from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


# ----------------------
# User Table
# ----------------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    # Relationship: one user → many items
    items = relationship("Item", back_populates="owner")


# ----------------------
# Item Table
# ----------------------
class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)

    # Foreign key linking to User
    owner_id = Column(Integer, ForeignKey("users.id"))

    # Relationship: item belongs to one user
    owner = relationship("User", back_populates="items")