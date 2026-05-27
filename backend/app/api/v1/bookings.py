from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.api import deps
from app.crud import booking as crud_booking
from app.schemas.booking import BookingCreate, BookingResponse
from app.errors.handlers import EventSphereException, NotFoundException

router = APIRouter()

@router.post("/", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def create_user_booking(
    *,
    db: Session = Depends(deps.get_db),
    booking_in: BookingCreate,
    current_user = Depends(deps.get_current_active_user)
) -> BookingResponse:
    booking = crud_booking.create_booking(
        db, 
        booking_in=booking_in, 
        user_id=current_user.id
    )
    if not booking:
        raise EventSphereException(
            message="Booking failed: Event capacity exceeded or invalid event ID."
        )
    return booking

@router.get("/", response_model=List[BookingResponse])
def read_user_bookings(
    db: Session = Depends(deps.get_db),
    current_user = Depends(deps.get_current_active_user)
) -> List[BookingResponse]:
    bookings = crud_booking.get_bookings_by_user(db, user_id=current_user.id)
    
    # Map SQL relation event title to flat camelCase field eventTitle expected by frontend
    for booking in bookings:
        if booking.event:
            booking.event_title = booking.event.title
            
    return bookings

@router.post("/{id}/cancel", response_model=BookingResponse)
def cancel_user_booking(
    id: str,
    db: Session = Depends(deps.get_db),
    current_user = Depends(deps.get_current_active_user)
) -> BookingResponse:
    booking = crud_booking.get_booking_by_id(db, booking_id=id)
    if not booking:
        raise NotFoundException(message=f"Booking code '{id}' could not be located")
        
    # Check permissions: user must own booking or be an admin
    if booking.user_id != current_user.id and current_user.role != "admin":
        raise EventSphereException(
            message="Access Denied: You do not have permissions to cancel this reservation."
        )
        
    cancelled_booking = crud_booking.cancel_booking(db, booking_id=id)
    if not cancelled_booking:
        raise EventSphereException(message="Booking is already marked as cancelled")
        
    if cancelled_booking.event:
        cancelled_booking.event_title = cancelled_booking.event.title
        
    return cancelled_booking
