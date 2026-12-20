# IEC-C38-Fast-API

# IEC-C38-Fast-API

## Corporate Event Management API

A RESTful API built with FastAPI for managing corporate events and employee registrations. The application allows users to create, view, update, and delete events, as well as register employees for events.

## Technologies Used

- **Python** – Backend programming language
- **FastAPI** – REST API framework
- **PostgreSQL (Neon)** – Relational database
- **SQLAlchemy** – Database ORM
- **Pydantic** – Data validation and serialization
- **Uvicorn** – ASGI server

## Project Structure

```text
IEC-C38-Fast-API/
│
├── main.py
├── db.py
├── models.py
├── schemas.py
├── services.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Features

### Event Management
- Create new events.
- Retrieve all events.
- Retrieve an event by ID.
- Update existing events.
- Delete events.

### Employee Registration
- Register employees for events.
- View event registrations.
- Cancel registrations.
- Prevent duplicate registrations.
- Enforce event capacity limits.

### Additional Features
- Pagination using `skip` and `limit`.
- Filter events by title.
- Filter events by date.
- Input validation using Pydantic.
- Appropriate HTTP error responses.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/events` | Create an event |
| GET | `/events` | Retrieve all events |
| GET | `/events/{event_id}` | Retrieve an event |
| PUT | `/events/{event_id}` | Update an event |
| DELETE | `/events/{event_id}` | Delete an event |
| POST | `/events/{event_id}/registrations` | Register an employee |
| GET | `/events/{event_id}/registrations` | View registrations |
| DELETE | `/registrations/{registration_id}` | Cancel registration |

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/rabeatayab1/IEC-C38-Fast-API
```

2. Navigate to the project directory:

```bash
cd IEC-C38-Fast-API
```

3. Create and activate a virtual environment.

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file and configure the database connection:

```env
SQLALCHEMY_DATABASE_URL=your_database_connection_string
```

6. Start the application:

```bash
uvicorn main:app --reload
```

## API Documentation

Once the application is running, access the interactive Swagger documentation at:

```text
http://127.0.0.1:8000/docs
```

## Database

The application uses PostgreSQL hosted on Neon. SQLAlchemy manages database operations and the Event and Registration models define the database tables.

## Validation and Business Rules

- Event titles cannot be empty.
- Event capacity must be greater than zero.
- Employee email addresses must be valid.
- An employee cannot register twice for the same event.
- Registrations are rejected when an event reaches maximum capacity.
- Requests for nonexistent events return appropriate HTTP errors.

## Author

Developed as a Corporate Event Management API project using FastAPI and PostgreSQL.