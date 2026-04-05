# Finance Data Processing and Access Control Backend

## Overview
This project is a backend system for a finance dashboard that manages users, financial records, and dashboard analytics with role-based access control.

## Tech Stack
- FastAPI (Python)
- SQLite
- SQLAlchemy
- Uvicorn

## Features
- User Management
- Financial Records CRUD
- Dashboard Summary (Income, Expense, Net Balance)
- Role-Based Access Logic
- Input Validation
- Data Persistence using SQLite
- Swagger API Documentation

## How to Run
1. Install dependencies:
pip install -r requirements.txt

2. Run server:
uvicorn app:app --reload

3. Open API Docs:
http://127.0.0.1:8000/docs

## API Endpoints
- POST /register → Create user
- POST /records → Create financial record
- GET /dashboard → Get summary data

## Database
SQLite database is used for data persistence.

## Notes
This project focuses on backend architecture, API design, database modeling, and access control logic.