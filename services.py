
from sqlalchemy.orm import Session
from models import Event, Registration
from schemas import EventCreate, EventUpdate, RegistrationCreate
from datetime import date


def create_event(db: Session, event: EventCreate):
    db_event = Event(**event.model_dump())
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event



def get_events(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    title: str | None = None,
    event_date: date | None = None
):
    query = db.query(Event)

    if title:
        query = query.filter(Event.title.ilike(f"%{title}%"))

    if event_date:
        query = query.filter(Event.date == event_date)

    return query.offset(skip).limit(limit).all()



def get_event(db: Session, event_id: int):
    return db.query(Event).filter(Event.id == event_id).first()


def update_event(db: Session, event_id: int, event: EventUpdate):
    db_event = get_event(db, event_id)

    if db_event is None:
        return None

    for key, value in event.model_dump().items():
        setattr(db_event, key, value)

    db.commit()
    db.refresh(db_event)
    return db_event


def delete_event(db: Session, event_id: int):
    db_event = get_event(db, event_id)

    if db_event is None:
        return None

    db.delete(db_event)
    db.commit()
    return db_event



def create_registration(db: Session, event_id: int, registration: RegistrationCreate):
    db_event = get_event(db, event_id)

    if db_event is None:
        return None

    existing_registration = db.query(Registration).filter(
        Registration.event_id == event_id,
        Registration.employee_email == registration.employee_email
    ).first()

    if existing_registration:
        return "duplicate"

    total_registrations = db.query(Registration).filter(
        Registration.event_id == event_id
    ).count()

    if total_registrations >= db_event.max_capacity:
        return "full"

    db_registration = Registration(
        event_id=event_id,
        employee_name=registration.employee_name,
        employee_email=registration.employee_email
    )

    db.add(db_registration)
    db.commit()
    db.refresh(db_registration)

    return db_registration



def get_event_registrations(db: Session, event_id: int):
    db_event = get_event(db, event_id)

    if db_event is None:
        return None

    return db.query(Registration).filter(
        Registration.event_id == event_id
    ).all()



def delete_registration(db: Session, registration_id: int):
    db_registration = db.query(Registration).filter(
        Registration.id == registration_id
    ).first()

    if db_registration is None:
        return None

    db.delete(db_registration)
    db.commit()

    return db_registration