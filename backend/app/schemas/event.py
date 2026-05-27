from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from pydantic.alias_generators import to_camel

class EventBase(BaseModel):
    title: str
    description: str
    category: str
    date: str
    time: str
    location_type: str = Field(..., serialization_alias="locationType", validation_alias="locationType")
    location: str
    price: float
    image_url: Optional[str] = Field(None, serialization_alias="imageUrl", validation_alias="imageUrl")
    organizer: str
    capacity: int
    available_tickets: int = Field(..., serialization_alias="availableTickets", validation_alias="availableTickets")

class EventCreate(EventBase):
    id: Optional[str] = None  # optional custom ID

class EventUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None
    location_type: Optional[str] = Field(None, serialization_alias="locationType", validation_alias="locationType")
    location: Optional[str] = None
    price: Optional[float] = None
    image_url: Optional[str] = Field(None, serialization_alias="imageUrl", validation_alias="imageUrl")
    organizer: Optional[str] = None
    capacity: Optional[int] = None
    available_tickets: Optional[int] = Field(None, serialization_alias="availableTickets", validation_alias="availableTickets")

class EventResponse(EventBase):
    id: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
