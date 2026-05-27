import uuid
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.event import Event
from app.schemas.event import EventCreate, EventUpdate

def get_event_by_id(db: Session, event_id: str) -> Optional[Event]:
    return db.query(Event).filter(Event.id == event_id).first()

def get_events(
    db: Session,
    *,
    search: Optional[str] = None,
    category: Optional[str] = None,
    location_type: Optional[str] = None,
    skip: int = 0,
    limit: int = 100
) -> List[Event]:
    query = db.query(Event)
    
    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            or_(
                Event.title.ilike(search_filter),
                Event.description.ilike(search_filter),
                Event.location.ilike(search_filter)
            )
        )
    if category:
        query = query.filter(Event.category == category)
    if location_type:
        query = query.filter(Event.location_type == location_type)
        
    return query.offset(skip).limit(limit).all()

def create_event(db: Session, event_in: EventCreate) -> Event:
    event_id = event_in.id or f"evt-{uuid.uuid4().hex[:8].upper()}"
    db_obj = Event(
        id=event_id,
        title=event_in.title,
        description=event_in.description,
        category=event_in.category,
        date=event_in.date,
        time=event_in.time,
        location_type=event_in.location_type,
        location=event_in.location,
        price=event_in.price,
        image_url=event_in.image_url,
        organizer=event_in.organizer,
        capacity=event_in.capacity,
        available_tickets=event_in.available_tickets
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_event(db: Session, db_obj: Event, event_in: EventUpdate) -> Event:
    # Convert Pydantic fields to a dictionary, ignoring unprovided fields
    update_data = event_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)
        
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_event(db: Session, event_id: str) -> Optional[Event]:
    db_obj = get_event_by_id(db, event_id)
    if db_obj:
        db.delete(db_obj)
        db.commit()
    return db_obj
