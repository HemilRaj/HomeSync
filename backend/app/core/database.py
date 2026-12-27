# SQLAlchemy database imports
from sqlalchemy import create_engine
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