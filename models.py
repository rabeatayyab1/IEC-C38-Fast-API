
from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from db import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    date = Column(Date, nullable=False)
    location = Column(String, nullable=False)
    max_capacity = Column(Integer, nullable=False)




class Registration(Base):
    __tablename__ = "registrations"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    employee_name = Column(String, nullable=False)
    employee_email = Column(String, nullable=False)
