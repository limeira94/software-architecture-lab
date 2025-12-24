# This is the main entry point for the application.
# It brings together the API routes, database connection, and other components.
# This project is structured as a simple monolith (v0) with a clear separation of concerns:
# - api/: Contains the API routes (controllers).
# - models/: Defines the ORM models (database schema).
# - schemas/: Defines the Pydantic models for data validation and serialization (DTOs).
# - services/: Implements the business logic.
# - repositories/: Handles data access and persistence.
# - database/: Manages the database connection and session.
# This structure is designed to be easily understandable and to serve as a foundation for future evolution,
# such as modularization or decomposition into microservices.

from fastapi import FastAPI
from app.database import engine, Base
from app.api import router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)