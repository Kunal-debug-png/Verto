from sqlalchemy.orm import Session
from model.product_schema import ProductCreate, ProductReturn, ProductUpdate
from model.product import Product
from fastapi import HTTPException
from typing import List

def create_item(db: Session, product: ProductCreate):
    db_product = Product(
        name=product.name, 
        description=product.description, 
        stock_qty=product.stock_qty,
        low_stock_threshold=product.low_stock_threshold
    )
    db.add(db_product)
    db.commit()    
    db.refresh(db_product)
    return db_product

def get_item(db: Session, id: int) -> ProductReturn:
    present = db.query(Product).filter(Product.id == id).first()
    if present:
        return ProductReturn.model_validate(present)
    else:
        raise HTTPException(status_code=404, detail="Item not found")

def delete_item(db: Session, id: int):
    present = db.query(Product).filter(Product.id == id).first()
    if present:
        db.delete(present)
        db.commit()
    else:
        raise HTTPException(status_code=404, detail="Item not found")

def decrease_qty(db: Session, id: int, decrease_qty: int):
    if decrease_qty <= 0:
        raise HTTPException(status_code=400, detail="Quantity to decrease must be positive")
    
    present = db.query(Product).filter(Product.id == id).first()
    if present:
        if present.stock_qty - decrease_qty < 0:
            raise HTTPException(status_code=400, detail=f"Cannot reduce quantity: insufficient stock. Available: {present.stock_qty}, Requested: {decrease_qty}")
        present.stock_qty -= decrease_qty
        db.commit()
        db.refresh(present)
        return present
    else:
        raise HTTPException(status_code=404, detail="Item not found")

def increase_qty(db: Session, id: int, increase_qty: int):
    if increase_qty <= 0:
        raise HTTPException(status_code=400, detail="Quantity to increase must be positive")
    
    present = db.query(Product).filter(Product.id == id).first()
    if present:
        present.stock_qty += increase_qty
        db.commit()
        db.refresh(present)
        return present
    else:
        raise HTTPException(status_code=404, detail="Item not found")

def get_all_items(db: Session) -> List[ProductReturn]:
    products = db.query(Product).all()
    return [ProductReturn.model_validate(product) for product in products]

def update_item(db: Session, id: int, product_update: ProductUpdate):
    present = db.query(Product).filter(Product.id == id).first()
    if not present:
        raise HTTPException(status_code=404, detail="Item not found")
    if product_update.name is not None:
        present.name = product_update.name
    if product_update.description is not None:
        present.description = product_update.description
    if product_update.low_stock_threshold is not None:
        present.low_stock_threshold = product_update.low_stock_threshold
    
    db.commit()
    db.refresh(present)
    return present



def get_low_stock_items_by_threshold(db: Session, threshold: int) -> List[ProductReturn]:
    products = db.query(Product).filter(Product.stock_qty <= threshold).all()
    return [ProductReturn.model_validate(product) for product in products]
