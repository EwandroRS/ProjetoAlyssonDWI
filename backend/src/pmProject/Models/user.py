from sqlalchemy import Column, Integer, String, DateTime, Function
from pmProject.Adapters.Database.db import Base



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    balance = Column(Integer, default=0)    
    full_name = Column(String)
    created_at = Column(DateTime, server_default=Function("now"))
    updated_at = Column(DateTime, server_default=Function("now"), onupdate=Function("now"))
    is_worker = Column(Integer, default=0) 

