from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from service.product_service import (
    create_item, get_item, get_all_items, update_item, delete_item, 
    decrease_qty, increase_qty, get_low_stock_items_by_threshold
)
from model.product_schema import ProductCreate, ProductReturn, ProductUpdate
from db.new_db import get_db
from typing import List

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=ProductReturn)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return create_item(db, product)

@router.get("/", response_model=List[ProductReturn])
def get_all_products(db: Session = Depends(get_db)):
    return get_all_items(db)

@router.get("/{product_id}", response_model=ProductReturn)
def get_product(product_id: int, db: Session = Depends(get_db)):
    return get_item(db, product_id)

@router.put("/{product_id}", response_model=ProductReturn)
def update_product(product_id: int, product_update: ProductUpdate, db: Session = Depends(get_db)):
    return update_item(db, product_id, product_update)

@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    delete_item(db, product_id)
    return {"message": "Product deleted successfully"}

@router.post("/{product_id}/add-stock")
def add_stock(product_id: int, quantity: int, db: Session = Depends(get_db)):
    updated_product = increase_qty(db, product_id, quantity)
    return {"message": f"Added {quantity} units to stock", "new_stock": updated_product.stock_qty}

@router.post("/{product_id}/reduce-stock")
def reduce_stock(product_id: int, quantity: int, db: Session = Depends(get_db)):
    updated_product = decrease_qty(db, product_id, quantity)
    return {"message": f"Reduced {quantity} units from stock", "new_stock": updated_product.stock_qty}

@router.get("/low-stock/{threshold}", response_model=List[ProductReturn])
def get_low_stock_products_by_threshold(threshold: int, db: Session = Depends(get_db)):
    return get_low_stock_items_by_threshold(db, threshold)
