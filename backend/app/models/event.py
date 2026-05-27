from sqlalchemy import Column, Integer, String, Float, DateTime, func
from app.core.database import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(String, primary_key=True, index=True)  # custom ID like 'evt-1'
    title = Column(String, nullable=False, index=True)
    description = Column(String, nullable=False)
    category = Column(String, nullable=False, index=True)
    date = Column(String, nullable=False)  # format YYYY-MM-DD
    time = Column(String, nullable=False)  # format HH:MM
    location_type = Column(String, nullable=False)  # 'physical' or 'virtual'
    location = Column(String, nullable=False)
    price = Column(Float, default=0.0, nullable=False)
    image_url = Column(String, nullable=True)
    organizer = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False)
    available_tickets = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
