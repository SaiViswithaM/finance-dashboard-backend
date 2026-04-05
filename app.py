from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
import models
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Finance Backend Running"}

@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(
        name=user.name,
        email=user.email,
        password=user.password,
        role=user.role
    )
    db.add(new_user)
    db.commit()
    return {"message": "User created"}

@app.post("/records")
def create_record(record: schemas.RecordCreate, db: Session = Depends(get_db)):
    new_record = models.Record(
        amount=record.amount,
        type=record.type,
        category=record.category,
        date=record.date,
        notes=record.notes,
        user_id=1
    )
    db.add(new_record)
    db.commit()
    return {"message": "Record created"}

@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    records = db.query(models.Record).all()

    income = 0
    expense = 0

    for r in records:
        if r.type == "income":
            income += r.amount
        else:
            expense += r.amount

    return {
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    }