from fastapi import FastAPI
from db.new_db import Base, engine
from controller.product_controller import router as product_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Verto Inventory Management")

app.include_router(product_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Verto Inventory Management API"}
