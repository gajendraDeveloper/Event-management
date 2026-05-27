# EventSphere Backend

This is the production-ready FastAPI backend for EventSphere. It is built with a modular, scalable architecture using SQLAlchemy ORM, PostgreSQL connection pools, Pydantic schemas, exception handlers, and structured logging.

## Folder Structure
```text
backend/
├── app/
│   ├── main.py                 # FastAPI application initializer
│   ├── core/
│   │   ├── config.py           # Settings configuration parser (Pydantic Settings)
│   │   ├── database.py         # SQLAlchemy engine sessionmaker
│   │   ├── security.py         # Hashing & JWT tokens encoders
│   │   └── logging.py          # Structured standard stdout logging
│   ├── models/                 # SQLAlchemy database models
│   │   ├── base.py
│   │   ├── user.py
│   │   ├── event.py
│   │   └── booking.py
│   ├── schemas/                # Pydantic validation schemas
│   │   ├── user.py
│   │   ├── event.py
│   │   └── booking.py
│   ├── crud/                   # Data access CRUD pattern utilities
│   │   ├── user.py
│   │   ├── event.py
│   │   └── booking.py
│   ├── api/                    # Versioned routes & dependency injection
│   │   ├── deps.py             # Shared DB and Auth dependencies
│   │   └── v1/
│   │       ├── api.py          # v1 router entrypoint
│   │       ├── auth.py         # Registration & OAuth2 token logins
│   │       ├── events.py       # Catalog query, filter & administrative routes
│   │       └── bookings.py     # Transaction-safe reservation routes
│   └── errors/
│       └── handlers.py         # Custom HTTP exception handling middlewares
├── .env                        # Local configuration
├── .env.example                # Configuration template
├── requirements.txt            # Python dependencies
└── README.md                   # Setup guide
```

## Setup Instructions

1. **Navigate to the backend folder**:
   ```bash
   cd backend
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server**:
   ```bash
   python -m uvicorn app.main:app --reload
   ```

5. **API Documentation**:
   Once running, access the interactive OpenAPI docs at:
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

## Database Configurations

By default, the application is configured to run on a local SQLite database (`sqlite:///./eventsphere.db`) in `.env` to enable immediate execution without database configurations.

To switch to a production-ready **PostgreSQL** database:
1. Edit the `.env` file.
2. Comment out or delete the `DATABASE_URL` line.
3. Supply your PostgreSQL server credentials:
   ```env
   POSTGRES_SERVER=localhost
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=your_password
   POSTGRES_DB=eventsphere
   POSTGRES_PORT=5432
   ```
4. The configuration module will automatically assemble the PostgreSQL URL and configure connection pooling (pool sizes, recycle rates, pre-pings) suitable for production environments.
