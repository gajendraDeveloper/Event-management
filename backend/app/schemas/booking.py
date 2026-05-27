from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class BookingBase(BaseModel):
    event_id: str = Field(..., serialization_alias="eventId", validation_alias="eventId")
    customer_name: str = Field(..., serialization_alias="customerName", validation_alias="customerName")
    customer_email: EmailStr = Field(..., serialization_alias="customerEmail", validation_alias="customerEmail")
    quantity: int = Field(default=1, ge=1, le=5, description="Number of tickets being reserved, maximum 5")

class BookingCreate(BookingBase):
    pass

class BookingResponse(BookingBase):
    id: str
    user_id: int = Field(..., serialization_alias="userId", validation_alias="userId")
    event_title: Optional[str] = Field(None, serialization_alias="eventTitle", validation_alias="eventTitle")
    total_price: float = Field(..., serialization_alias="totalPrice", validation_alias="totalPrice")
    status: str
    booking_date: str = Field(..., serialization_alias="bookingDate", validation_alias="bookingDate")
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
