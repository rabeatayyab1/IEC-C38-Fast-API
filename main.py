
from fastapi import FastAPI, Depends, status, HTTPException
from sqlalchemy.orm import Session

from db import engine, SessionLocal, Base
from models import Event, Registration
from schemas import EventCreate, EventUpdate, EventResponse, RegistrationCreate
from datetime import date

from services import (
    create_event,
    get_events,
    get_event,
    update_event,
    delete_event,
    create_registration,
    get_event_registrations,
    delete_registration
)

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Corporate Event Management API",
    description="API for managing corporate events and registrations",
    version="1.0.0"
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post(
    "/events",
    response_model=EventResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_event(
    event: EventCreate,
    db: Session = Depends(get_db)
):
    return create_event(db, event)





@app.get(
    "/events",
    response_model=list[EventResponse]
)
def read_all_events(
    skip: int = 0,
    limit: int = 10,
    title: str | None = None,
    event_date: date | None = None,
    db: Session = Depends(get_db)
):
    return get_events(
        db,
        skip=skip,
        limit=limit,
        title=title,
        event_date=event_date
    )


@app.get(
    "/events/{event_id}",
    response_model=EventResponse
)
def read_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    db_event = get_event(db, event_id)

    if db_event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return db_event




@app.put(
    "/events/{event_id}",
    response_model=EventResponse
)
def update_existing_event(
    event_id: int,
    event: EventUpdate,
    db: Session = Depends(get_db)
):
    db_event = update_event(db, event_id, event)

    if db_event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return db_event



@app.delete(
    "/events/{event_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_existing_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    db_event = delete_event(db, event_id)

    if db_event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return None



@app.post(
    "/events/{event_id}/registrations",
    status_code=status.HTTP_201_CREATED
)
def register_for_event(
    event_id: int,
    registration: RegistrationCreate,
    db: Session = Depends(get_db)
):
    result = create_registration(db, event_id, registration)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    if result == "duplicate":
        raise HTTPException(
            status_code=409,
            detail="Employee is already registered for this event"
        )

    if result == "full":
        raise HTTPException(
            status_code=409,
            detail="Event has reached maximum capacity"
        )

    return result


@app.get(
    "/events/{event_id}/registrations"
)
def read_event_registrations(
    event_id: int,
    db: Session = Depends(get_db)
):
    registrations = get_event_registrations(db, event_id)

    if registrations is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return registrations


@app.delete(
    "/registrations/{registration_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def cancel_registration(
    registration_id: int,
    db: Session = Depends(get_db)
):
    registration = delete_registration(db, registration_id)

    if registration is None:
        raise HTTPException(
            status_code=404,
            detail="Registration not found"
        )

    return None
