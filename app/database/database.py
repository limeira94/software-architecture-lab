import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# This is the connection URL to the PostgreSQL database.
# In a real application, this should be loaded from a configuration file or environment variable.
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/db")

# The engine is the entry point to the database.
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# The SessionLocal class is a factory for creating new Session objects.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# The Base class is a factory for creating new ORM models.
Base = declarative_base()
