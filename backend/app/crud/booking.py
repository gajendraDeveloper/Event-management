import uuid
from datetime import date
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.booking import Booking
from app.models.event import Event
from app.schemas.booking import BookingCreate

def get_booking_by_id(db: Session, booking_id: str) -> Optional[Booking]:
    return db.query(Booking).filter(Booking.id == booking_id).first()

def get_bookings_by_user(db: Session, user_id: int) -> List[Booking]:
    return db.query(Booking).filter(Booking.user_id == user_id).all()

def create_booking(db: Session, booking_in: BookingCreate, user_id: int) -> Optional[Booking]:
    # Lock the event row for update inside the transaction block to prevent concurrent overselling
    event = db.query(Event).filter(Event.id == booking_in.event_id).with_for_update().first()
    
    if not event or event.available_tickets < booking_in.quantity:
        return None
        
    # Deduct tickets from remaining capacity
    event.available_tickets -= booking_in.quantity
    db.add(event)
    
    # Calculate pricing: Free events have no fees, paid ones have a flat $2.50 fee
    subtotal = event.price * booking_in.quantity
    service_fee = 0.00 if event.price == 0.0 else 2.50
    total_price = subtotal + service_fee
    
    booking_id = f"BKG-{uuid.uuid4().hex[:7].upper()}"
    db_obj = Booking(
        id=booking_id,
        event_id=event.id,
        user_id=user_id,
        customer_name=booking_in.customer_name,
        customer_email=booking_in.customer_email,
        quantity=booking_in.quantity,
        total_price=total_price,
        status="confirmed",
        booking_date=date.today().isoformat()
    )
    
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    
    # Pre-populate event title for ease of JSON serialization
    db_obj.event_title = event.title
    return db_obj

def cancel_booking(db: Session, booking_id: str) -> Optional[Booking]:
    booking = get_booking_by_id(db, booking_id)
    if not booking or booking.status == "cancelled":
        return None
        
    # Refund tickets to event capacity
    event = db.query(Event).filter(Event.id == booking.event_id).with_for_update().first()
    if event:
        event.available_tickets += booking.quantity
        db.add(event)
        
    booking.status = "cancelled"
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking
