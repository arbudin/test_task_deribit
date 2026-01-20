from sqlalchemy import ForeignKey, Column, Integer, String, Float, DateTime, Numeric, func
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, declarative_base

Base = declarative_base()

#
class PriceTick(Base):
    __tablename__ = "price_tick"

    id = Column(Integer, primary_key=True)
    ticker = Column(String, index=True)
    price = Column(Numeric, index=True)
    timestamp = Column(Integer, index=True)
    created_at = Column(DateTime, server_default=func.now())
