# Address Book API

## Overview

This project is a RESTful API developed using FastAPI. It allows users to manage an address book by creating, retrieving, updating, deleting, and searching addresses stored in an SQLite database.

## Features

- Create Address
- View All Addresses
- View Address by ID
- Update Address
- Delete Address
- Search Addresses within a given distance
- SQLite Database
- Input Validation using Pydantic
- Logging
- Swagger API Documentation

## Technologies Used

- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Geopy

## Installation

### Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Navigate to Project

```bash
cd address-book-api
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python -m uvicorn app.main:app --reload
```

### Swagger Documentation

```
http://127.0.0.1:8000/docs
```

## Project Structure

```
address-book-api
│
├── app
│   ├── crud.py
│   ├── database.py
│   ├── logger.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── utils.py
│   └── routers
│       └── address.py
│
├── README.md
├── requirements.txt
└── .gitignore
```