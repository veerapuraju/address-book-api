# Address Book API

## Overview

The Address Book API is a RESTful web application developed using **FastAPI**. It allows users to create, retrieve, update, delete, and search addresses stored in an SQLite database.

The application validates user input using Pydantic models and provides interactive API documentation through FastAPI's built-in Swagger UI.

---

## Features

- Create a new address
- View all addresses
- View a specific address by ID
- Update an existing address
- Delete an address
- Search addresses within a specified distance using latitude and longitude
- Input validation using Pydantic
- SQLite database integration using SQLAlchemy
- Logging using Python's logging module
- Interactive Swagger UI for testing APIs

---

## Technologies Used

- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Geopy
- Uvicorn

---

## Project Structure

```
address-book-api/
│
├── app/
│   ├── routers/
│   │   ├── __init__.py
│   │   └── address.py
│   │
│   ├── __init__.py
│   ├── crud.py
│   ├── database.py
│   ├── logger.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── utils.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/veerapuraju/address-book-api.git
```

### 2. Navigate to the Project Folder

```bash
cd address-book-api
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m uvicorn app.main:app --reload
```

---

## API Documentation

After starting the server, open:

**Swagger UI**

```
http://127.0.0.1:8000/docs
```

**ReDoc**

```
http://127.0.0.1:8000/redoc
```

---

## Available APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Home endpoint |
| POST | `/addresses/` | Create a new address |
| GET | `/addresses/` | Retrieve all addresses |
| GET | `/addresses/{address_id}` | Retrieve an address by ID |
| PUT | `/addresses/{address_id}` | Update an address |
| DELETE | `/addresses/{address_id}` | Delete an address |
| GET | `/addresses/search/` | Search addresses within a specified distance |

---

## Sample Request

### Create Address

```json
{
  "name": "Raju",
  "street": "MG Road",
  "city": "Bangalore",
  "state": "Karnataka",
  "country": "India",
  "zipcode": "560001",
  "latitude": 12.9716,
  "longitude": 77.5946
}
```

---

## Search Example

```
GET /addresses/search/?latitude=12.9716&longitude=77.5946&distance=5
```

This endpoint returns all addresses located within **5 kilometers** of the specified coordinates.

---

## Logging

The application uses Python's built-in **logging** module to record important events, including:

- API startup
- Address creation
- Address updates
- Address deletion
- Search operations

---

## Validation

The API validates incoming requests using **Pydantic**.

Validation includes:

- Required fields
- Latitude must be between **-90** and **90**
- Longitude must be between **-180** and **180**

---

## Database

The application uses **SQLite** as the database and **SQLAlchemy ORM** for database operations.

The database is automatically created when the application starts.

---

## Author

**Veerapu Raju**

GitHub: https://github.com/veerapuraju
