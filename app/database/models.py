from sqlalchemy import Column, Integer, String, ForeignKey, Date, Numeric
from sqlalchemy.orm import relationship

from app.database.connection import Base


# Таблиця рекламних кампаній
class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    channel = Column(String(50), nullable=False)
    budget = Column(Numeric(12, 2), nullable=False)

    orders = relationship("Order", back_populates="campaign")


# Таблиця клієнтів
class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    company = Column(String(100))

    orders = relationship("Order", back_populates="customer")


# Таблиця замовлень
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    total_amount = Column(Numeric(12, 2), nullable=False)
    order_date = Column(Date, nullable=False)
    delivery_status = Column(String(50), nullable=False)

    customer = relationship("Customer", back_populates="orders")
    campaign = relationship("Campaign", back_populates="orders")
