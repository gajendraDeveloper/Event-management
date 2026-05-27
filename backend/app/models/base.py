# Import all models to register them on the Base.metadata
# This is required for automatic schema detection by Alembic (migrations)
from app.core.database import Base # noqa
from app.models.user import User # noqa
from app.models.event import Event # noqa
from app.models.booking import Booking # noqa
