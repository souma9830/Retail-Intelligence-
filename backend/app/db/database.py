from sqlalchemy import create_engine
from sqlalchemy import URL
from sqlalchemy.orm import sessionmaker

from core.config import settings

DATABASE_URL=URL.create(
    drivername="postgresql+psycopg",
    username=settings.DB_USER,
    password=settings.DB_PASSWORD,
    host=settings.DB_HOST,
    port=settings.DB_PORT,
    database=settings.DB_NAME,
)
#postgresql+psycopg://username:password@host:port/database_name
engine=create_engine(
    DATABASE_URL,
    echo=True
)
SessionLocal=sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

def get_db():
    db=SessionLocal()

    try:
        yield db
    finally:
        db.close()