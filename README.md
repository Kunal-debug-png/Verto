# Verto Inventory Management API

A FastAPI-based REST API for simple inventory management with MySQL and SQLAlchemy. It provides CRUD operations for products, stock adjustments, and a low-stock query.

## Tech stack
- FastAPI
- SQLAlchemy ORM
- MySQL (via PyMySQL)
- Pydantic v2
- Uvicorn ASGI server

## Project structure
- main.py: Application entrypoint and router registration
- controller/product_controller.py: HTTP routes for product endpoints
- service/product_service.py: Business logic and DB operations
- model/product.py: SQLAlchemy model definition
- model/product_schema.py: Pydantic request/response schemas
- db/new_db.py: Database engine, session factory, and Base
- requirements.txt: Python dependencies

## Requirements
- Python 3.10+ recommended
- MySQL 8+
- pip

## Setup
1) Clone or download the project
2) Create and activate a virtual environment (optional but recommended)
3) Install dependencies

Windows PowerShell

````powershell path=null start=null
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
````

macOS or Linux

````bash path=null start=null
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
````

## Database configuration
Update the MySQL connection string in db/new_db.py to match your local credentials. Example format:

````text path=null start=null
mysql+pymysql://<user>:<password>@localhost:3306/verto
````

Create the database before starting the app. Example:

````bash path=null start=null
mysql -u <user> -p -e "CREATE DATABASE verto;"
````

Note: Tables are created automatically on startup via Base.metadata.create_all in main.py.

## Running the application
Start the development server with Uvicorn:

````bash path=null start=null
uvicorn main:app --reload
````

By default, the API will be available at:
- http://127.0.0.1:8000/
- Interactive API docs: http://127.0.0.1:8000/docs
- ReDoc docs: http://127.0.0.1:8000/redoc

## Data model
Table: products
- id: integer, primary key
- name: string, required
- description: string, required
- stock_qty: integer, required
- low_stock_threshold: integer, default 10

## API endpoints
Base URL: http://127.0.0.1:8000

Products
- POST /products/
  - Body: ProductCreate { name, description, stock_qty, low_stock_threshold? }
  - Response: ProductReturn
- GET /products/
  - Response: List[ProductReturn]
- GET /products/{product_id}
  - Response: ProductReturn
- PUT /products/{product_id}
  - Body: ProductUpdate { name?, description?, low_stock_threshold? }
  - Response: ProductReturn
- DELETE /products/{product_id}
  - Response: { message }
- POST /products/{product_id}/add-stock?quantity={int}
  - Response: { message, new_stock }
- POST /products/{product_id}/reduce-stock?quantity={int}
  - Response: { message, new_stock }
- GET /products/low-stock/{threshold}
  - Response: List[ProductReturn]

## Example requests
Create a product

````bash path=null start=null
curl -X POST "http://127.0.0.1:8000/products/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notebook A5",
    "description": "Ruled notebook",
    "stock_qty": 100,
    "low_stock_threshold": 10
  }'
````

Increase stock by 5

````bash path=null start=null
curl -X POST "http://127.0.0.1:8000/products/1/add-stock?quantity=5"
````

List low-stock items where stock <= 8

````bash path=null start=null
curl "http://127.0.0.1:8000/products/low-stock/8"
````

## Notes
- Pydantic v2 is configured with from_attributes = True for ORM model serialization.
- Errors return standard FastAPI HTTPException responses.
- Adjust uvicorn host and port with --host and --port flags if needed.
