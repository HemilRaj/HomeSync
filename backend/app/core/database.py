# SQLAlchemy database imports
from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings

# Create PostgreSQL database engine
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping =True
)
# Database session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
# Base class for all database models
Base = declarative_base()

#Test Database connection
def test_db_connection():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
        return True
        
# Provides a database session to API endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
