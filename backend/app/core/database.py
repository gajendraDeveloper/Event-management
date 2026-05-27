from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

# Adjust engine parameters based on database dialect
connect_args = {}
if settings.DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}
    engine = create_engine(
        settings.DATABASE_URL, 
        connect_args=connect_args
    )
else:
    # Production-ready PostgreSQL connection pooling configurations
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,  # Check connection health before checking out
        pool_size=10,        # Number of connections to keep open
        max_overflow=20,     # Maximum number of overflow connections
        pool_recycle=3600,   # Recycle connections after an hour
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
