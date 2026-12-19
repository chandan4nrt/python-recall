from sqlalchemy.orm import Session
from models import Student
from schemas import StudentCreate


# CREATE
def create_student(db: Session, student: StudentCreate):
    new_student = Student(**student.model_dump())

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# READ ALL
def get_students(db: Session):
    return db.query(Student).all()


# READ ONE
def get_student(db: Session, student_id: int):
    return db.query(Student).filter(
        Student.id == student_id
    ).first()


# UPDATE
def update_student(
    db: Session,
    student_id: int,
    student_data: StudentCreate
):
    student = get_student(db, student_id)

    if not student:
        return None

    for key, value in student_data.model_dump().items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student


# DELETE
def delete_student(db: Session, student_id: int):
    student = get_student(db, student_id)

    if not student:
        return None

    db.delete(student)
    db.commit()

    return student