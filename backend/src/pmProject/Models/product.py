from sqlalchemy import Column, Integer, String, DateTime, Function
from pmProject.Adapters.Database.db import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    description = Column(String)
    price = Column(Integer)
    created_at = Column(DateTime, server_default=Function("now"))
    updated_at = Column(DateTime, server_default=Function("now"), onupdate=Function("now"))
