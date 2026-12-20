
from datetime import date
from pydantic import BaseModel, Field, ConfigDict, EmailStr

class EventCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: str | None = None
    date: date
    location: str
    max_capacity: int = Field(..., gt=0)


class EventUpdate(BaseModel):
    title: str = Field(..., min_length=1)
    description: str | None = None
    date: date
    location: str
    max_capacity: int = Field(..., gt=0)


class EventResponse(BaseModel):
    id: int
    title: str
    description: str | None
    date: date
    location: str
    max_capacity: int

    model_config = ConfigDict(from_attributes=True)



class RegistrationCreate(BaseModel):
    employee_name: str = Field(..., min_length=1)
    employee_email: EmailStr
