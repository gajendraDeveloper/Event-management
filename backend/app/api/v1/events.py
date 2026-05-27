from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.api import deps
from app.crud import event as crud_event
from app.schemas.event import EventCreate, EventUpdate, EventResponse
from app.errors.handlers import NotFoundException

router = APIRouter()

@router.get("/", response_model=List[EventResponse])
def read_events(
    db: Session = Depends(deps.get_db),
    search: Optional[str] = Query(None, description="Search term for matching titles or locations"),
    category: Optional[str] = Query(None, description="Filter list by event category type"),
    location_type: Optional[str] = Query(None, alias="locationType", description="Filter list by event format (physical vs virtual)"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1)
) -> List[EventResponse]:
    events = crud_event.get_events(
        db, 
        search=search, 
        category=category, 
        location_type=location_type, 
        skip=skip, 
        limit=limit
    )
    return events

@router.get("/{id}", response_model=EventResponse)
def read_event(
    id: str,
    db: Session = Depends(deps.get_db)
) -> EventResponse:
    event = crud_event.get_event_by_id(db, event_id=id)
    if not event:
        raise NotFoundException(message=f"Event code '{id}' could not be located")
    return event

@router.post("/", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(
    *,
    db: Session = Depends(deps.get_db),
    event_in: EventCreate,
    current_admin = Depends(deps.get_current_admin_user)
) -> EventResponse:
    return crud_event.create_event(db, event_in=event_in)

@router.put("/{id}", response_model=EventResponse)
def update_event(
    *,
    id: str,
    db: Session = Depends(deps.get_db),
    event_in: EventUpdate,
    current_admin = Depends(deps.get_current_admin_user)
) -> EventResponse:
    event = crud_event.get_event_by_id(db, event_id=id)
    if not event:
        raise NotFoundException(message=f"Event code '{id}' could not be located")
    return crud_event.update_event(db, db_obj=event, event_in=event_in)

@router.delete("/{id}", response_model=EventResponse)
def delete_event(
    id: str,
    db: Session = Depends(deps.get_db),
    current_admin = Depends(deps.get_current_admin_user)
) -> EventResponse:
    event = crud_event.get_event_by_id(db, event_id=id)
    if not event:
        raise NotFoundException(message=f"Event code '{id}' could not be located")
    return crud_event.delete_event(db, event_id=id)
