from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import crud
from database import engine, get_db
from schemas import StudentCreate, StudentResponse

app = FastAPI(title="Student Management API")


# Automatically create tables if they don't exist
models.Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "FastAPI + PostgreSQL is working!"}


# CREATE STUDENT
@app.post("/students", response_model=StudentResponse)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return crud.create_student(db, student)


# GET ALL STUDENTS
@app.get("/students", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


# GET STUDENT BY ID
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# UPDATE STUDENT
@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    updated_student = crud.update_student(db, student_id, student)

    if not updated_student:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_student


# DELETE STUDENT
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    deleted_student = crud.delete_student(db, student_id)

    if not deleted_student:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}