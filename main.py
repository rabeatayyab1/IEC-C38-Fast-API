
from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from db import engine, SessionLocal, Base
from models import Event, Registration
from schemas import EventCreate, EventResponse
from services import create_event, get_events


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
    db: Session = Depends(get_db)
):
    return get_events(db)