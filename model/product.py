from db.new_db import Base
from sqlalchemy import Column,Integer,String


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=False)
    stock_qty = Column(Integer, nullable=False)
    low_stock_threshold = Column(Integer, nullable=False, default=10)
