from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine
from app.api.v1.api import api_router
from app.errors.handlers import setup_exception_handlers
from app.core.logging import logger

# Create tables on startup (fallback for development without Alembic migrations)
try:
    from app.models.base import Base
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables verified and initialized successfully.")
    
    # Seeding default users and events
    from app.core.database import SessionLocal
    from app.models.user import User
    from app.models.event import Event
    from app.core.security import get_password_hash
    
    db = SessionLocal()
    try:
        # Check if users exist, if not seed them
        admin_exists = db.query(User).filter(User.email == "admin@gmail.com").first()
        if not admin_exists:
            logger.info("Seeding database with admin user...")
            admin_user = User(
                email="admin@gmail.com",
                hashed_password=get_password_hash("Admin@123"),
                name="Alexander (Admin)",
                role="admin",
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            logger.info("New admin seeded successfully.")

        # Clean up old default admin if present
        old_admin = db.query(User).filter(User.email == "admin@eventsphere.com").first()
        if old_admin:
            db.delete(old_admin)
            db.commit()
            logger.info("Removed old default admin user.")

        # Ensure default attendee user exists
        attendee_exists = db.query(User).filter(User.email == "user@eventsphere.com").first()
        if not attendee_exists:
            attendee_user = User(
                email="user@eventsphere.com",
                hashed_password=get_password_hash("password"),
                name="Sarah Miller",
                role="attendee",
                is_active=True
            )
            db.add(attendee_user)
            db.commit()
            logger.info("Default attendee seeded successfully.")
            
        # Check if events exist, if not seed them
        if not db.query(Event).first():
            logger.info("Seeding database with default events...")
            default_events = [
                Event(
                    id="evt-1",
                    title="Synergy Tech Conference 2026",
                    description="Join leading industry developers and tech professionals to explore the future of Vue, AI integrations, and cloud architectures. A full day of expert keynotes, technical workshops, and direct networking opportunities.",
                    category="technology",
                    date="2026-06-15",
                    time="09:00",
                    location_type="physical",
                    location="Metropolitan Pavilion, San Francisco, CA",
                    price=299.00,
                    image_url="https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=800&auto=format&fit=crop&q=60",
                    organizer="TechSynergy Group",
                    capacity=150,
                    available_tickets=42
                ),
                Event(
                    id="evt-2",
                    title="Acoustic Waves Live",
                    description="Experience an intimate evening featuring stunning acoustic performances from top local indie singer-songwriters. Beautiful setting, refreshments included, and incredible sound stages.",
                    category="music",
                    date="2026-07-22",
                    time="20:00",
                    location_type="physical",
                    location="Austin Sound Lodge, Austin, TX",
                    price=45.00,
                    image_url="https://images.unsplash.com/photo-1470225620780-dba8ba36b745?w=800&auto=format&fit=crop&q=60",
                    organizer="Waves Music Co",
                    capacity=60,
                    available_tickets=12
                ),
                Event(
                    id="evt-3",
                    title="Mastering Advanced Composables",
                    description="Learn clean code architectural strategies in Vue 3. We cover modular states, API interceptors, reusable hooks, performance profiling, and test configurations for high-traffic frontends.",
                    category="workshop",
                    date="2026-06-30",
                    time="14:00",
                    location_type="virtual",
                    location="Zoom webinar (Interactive access details provided)",
                    price=99.00,
                    image_url="https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=800&auto=format&fit=crop&q=60",
                    organizer="Frontend Academy",
                    capacity=50,
                    available_tickets=25
                ),
                Event(
                    id="evt-4",
                    title="The Comedy Hour Live Showcase",
                    description="Get ready for non-stop laughs from top award-winning comedians touring nationally. Drinks and light foods are served at tables throughout the venue.",
                    category="comedy",
                    date="2026-06-10",
                    time="21:00",
                    location_type="physical",
                    location="Laugh Factory Center, New York, NY",
                    price=0.00,
                    image_url="https://images.unsplash.com/photo-1516280440614-37939bbacd6a?w=800&auto=format&fit=crop&q=60",
                    organizer="Giggle Central Inc",
                    capacity=100,
                    available_tickets=0
                ),
                Event(
                    id="evt-5",
                    title="Visual Design Systems 101",
                    description="An introductory workshop to structuring unified layout systems: design variables, semantic color tokens, atomic components, and responsive alignments that developers love to use.",
                    category="design",
                    date="2026-08-05",
                    time="10:00",
                    location_type="virtual",
                    location="Figma Live Class Link",
                    price=25.00,
                    image_url="https://images.unsplash.com/photo-1550684848-fac1c5b4e853?w=800&auto=format&fit=crop&q=60",
                    organizer="UXCraft Studio",
                    capacity=100,
                    available_tickets=80
                )
            ]
            for ev in default_events:
                db.add(ev)
            db.commit()
            logger.info("Default events seeded successfully.")
    except Exception as se:
        logger.error(f"Error seeding database: {str(se)}")
        db.rollback()
    finally:
        db.close()
except Exception as e:
    logger.error(f"Error initializing database tables during startup: {str(e)}")

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS configuration setup
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Register custom global exception handlers
setup_exception_handlers(app)

# Include API v1 router
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to EventSphere API",
        "docs_url": "/docs",
        "status": "healthy"
    }
