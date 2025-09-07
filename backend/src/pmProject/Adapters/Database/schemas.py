from pydantic import BaseModel

# ===========================
# Schemas Pydantic
# ===========================
class ProductSchema(BaseModel):
    id: int
    full_name: str
    price: float
    created_at: str
    updated_at: str


class UserSchema(BaseModel):
    id: int
    full_name: str
    balance: int
    created_at: str
    updated_at: str
    is_worker: int
    email: str
    
