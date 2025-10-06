from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = "mysql+pymysql://root:1234%40Kunal@localhost:3306/verto"

engine=create_engine(DATABASE_URL)
Session=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()

def get_db():
    db=Session()
    try:
        yield db
    finally:
        db.close()