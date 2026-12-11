from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from db.database import get_db
from api.v1.endpoints.sales import router as sales_router

app=FastAPI(
    title="Retail Intelligence APP",
    description="Backend API for the Retail App",
    version="1.0.0"
)

@app.get('/')
def home():
    return{
        "message":"Welcome to Retails Intelligence API",
        "project":"Retail supply chain Platform",
        "status":"running"
    }

@app.get("/health")

def health_check():
    return {
        "status":"Healthy"
    }

@app.get("/health/db")
def database_health(db: Session=Depends(get_db)):
    try:
        result=db.execute(text("SELECT 1")).scalar_one()
        if result==1:
            return {
                "status":"healthy",
                "database":"connected"
            }

    except:
        raise HTTPException(
            status_code=503,
            details="Database connection failed "
        )
    
app.include_router(sales_router,prefix="/api/v1")