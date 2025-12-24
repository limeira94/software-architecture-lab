# Simple Monolithic Backend (v0)

This project is a simple monolithic backend for a payment system, built with Python, FastAPI, and PostgreSQL. It's designed with a focus on architectural clarity and to serve as a foundation for future evolution.

## Architectural Requirements

*   **Traditional monolithic architecture (v0)**
*   Simple, readable, and well-organized code
*   Clear separation of responsibilities (API, domain, persistence)
*   No microservices, messaging systems, or unnecessary complexity

## Initial Features

*   Create a payment
*   List payments
*   Get payment by ID
*   Update payment status (PENDING, PAID, FAILED)

## Tech Stack

*   FastAPI
*   SQLAlchemy
*   PostgreSQL
*   Pydantic
*   Docker

## Folder Structure

```
app/
├── main.py                 # Main entry point for the application
├── api/                    # API routes (controllers)
│   ├── __init__.py
│   └── api.py
├── database/               # Database connection and session management
│   ├── __init__.py
│   └── database.py
├── models/                 # ORM models (database schema)
│   ├── __init__.py
│   └── models.py
├── repositories/           # Data access and persistence
│   ├── __init__.py
│   └── repositories.py
├── schemas/                # Pydantic models for data validation and serialization (DTOs)
│   ├── __init__.py
│   └── schemas.py
└── services/               # Business logic
    ├── __init__.py
    └── services.py
Dockerfile                  # Dockerfile for the API
docker-compose.yml          # Docker Compose file for running the application
```

## How to run the application

1.  **Start the application:**
    Open a terminal and run the following command to start the PostgreSQL database and the FastAPI application using Docker Compose:
    ```bash
    docker-compose up --build
    ```

The application will be running at `http://127.0.0.1:8000`.

## How to test the application

You can use the automatically generated documentation at `http://127.0.0.1:8000/docs` to test the API endpoints.

### Create a payment

*   Go to `http://127.0.0.1:8000/docs`.
*   Find the `POST /payments/` endpoint and click on "Try it out".
*   Fill in the request body with the payment details, for example:
    ```json
    {
      "amount": 100.5,
      "currency": "USD"
    }
    ```
*   Click on "Execute" to send the request.

### List payments

*   Go to `http://127.0.0.1:8000/docs`.
*   Find the `GET /payments/` endpoint and click on "Try it out".
*   Click on "Execute" to send the request.

### Get payment by ID

*   Go to `http://127.0.0.1:8000/docs`.
*   Find the `GET /payments/{payment_id}` endpoint and click on "Try it out".
*   Enter a payment ID in the "payment_id" field.
*   Click on "Execute" to send the request.

### Update payment status

*   Go to `http://127.0.0.1:8000/docs`.
*   Find the `PUT /payments/{payment_id}/status` endpoint and click on "Try it out".
*   Enter a payment ID in the "payment_id" field.
*   Select a status from the dropdown menu in the "status" field.
*   Click on "Execute" to send the request.