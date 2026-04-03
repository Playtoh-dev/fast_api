from sqlalchemy import create_engine,text   
from fastapi import status
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from dotenv import load_dotenv
from urllib.parse import quote_plus
from app.schemas import ApiResponse
import os

load_dotenv()
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD")) 
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
print("NAME:", DB_NAME)


Base_url = (
    f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}@{DB_HOST},{DB_PORT}/{DB_NAME}"
    f"?driver=ODBC+Driver+18+for+SQL+Server"
    f"&TrustServerCertificate=yes"
    f"&Encrypt=no"
    f"&timeout=30"
)

engine = create_engine(Base_url,
    pool_size=5,          
    max_overflow=10,     
    pool_timeout=15,      
    pool_recycle=1800,     
    pool_pre_ping=True )
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def executeSp(sp_name: str, params: dict, db) -> dict:
    retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": status.HTTP_500_INTERNAL_SERVER_ERROR}
    try:
        param_str = ",".join([f"@{key}='{value}'" for key, value in params.items()])
        query = f"EXEC {sp_name} {param_str}"
        result = db.execute(text(query))
        data = result.mappings().all() or []
        return ApiResponse(
            status=True,
            message="Stored procedure executed successfully",
            data=[dict(row) for row in data] if data else [],
            status_code=status.HTTP_200_OK
        ).model_dump()
    except Exception as e:
        retVal["message"]=str(e)
    return retVal