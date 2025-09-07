# pmProject/Apis/crudMethods.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from pmProject.Adapters.Database.db import getDatabase
from pmProject.Models.product import Product
from pmProject.Models.user import User
from pmProject.Adapters.Database.schemas import ProductSchema, UserSchema


router = APIRouter()

# ===========================
# Product Routes
# ===========================
@router.get("/products/{product_id}")
def getProduct(product_id: int, db: Session = Depends(getDatabase)):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product

@router.get("/products")
def getProducts(db: Session = Depends(getDatabase)):
    return db.query(Product).all()

@router.get("/products/search/")
def searchProducts(name: str = None, min_price: float = None, max_price: float = None, db: Session = Depends(getDatabase)):
    query = db.query(Product)
    if name:
        query = query.filter(Product.name.ilike(f"%{name}%"))
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    return query.all()

@router.post("/products", response_model=ProductSchema)
def createProduct(product: ProductSchema, db: Session = Depends(getDatabase)):
    db_product = Product(name=product.name, price=product.price)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.put("/products/{product_id}", response_model=ProductSchema)
def updateProduct(product_id: int, product: ProductSchema, db: Session = Depends(getDatabase)):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db_product.name = product.name
    db_product.price = product.price
    db.commit()
    db.refresh(db_product)
    return db_product

@router.delete("/products/{product_id}")
def deleteProduct(product_id: int, db: Session = Depends(getDatabase)):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return {"message": f"Product {product_id} deleted"}

# ===========================
# User Routes
# ===========================
@router.get("/users/{user_id}")
def getUser(user_id: int, db: Session = Depends(getDatabase)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.get("/users")
def getUsers(db: Session = Depends(getDatabase)):
    return db.query(User).all()

@router.get("/users/search/")
def searchUsers(email: str = None, name: str = None, db: Session = Depends(getDatabase)):
    query = db.query(User)
    if email:
        query = query.filter(User.email.ilike(f"%{email}%"))
    if name:
        query = query.filter(User.full_name.ilike(f"%{name}%"))
    return query.all()

@router.post("/users", response_model=UserSchema)
def createUser(user: UserSchema, db: Session = Depends(getDatabase)):
    db_user = User(email=user.email, full_name=user.full_name)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.put("/users/{user_id}", response_model=UserSchema)
def updateUser(user_id: int, user: UserSchema, db: Session = Depends(getDatabase)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.email = user.email
    db_user.full_name = user.full_name
    db.commit()
    db.refresh(db_user)
    return db_user

@router.delete("/users/{user_id}")
def deleteUser(user_id: int, db: Session = Depends(getDatabase)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)
    db.commit()
    return {"message": f"User {user_id} deleted"}
