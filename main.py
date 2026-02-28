from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from . import schemas, crud

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="LMS FastAPI")


@app.get("/")
def root():
    return {"message": "LMS API is running 🚀"}


# ---------- USERS ----------
@app.post("/users/", response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_email(db, user.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db, user)


@app.get("/users/", response_model=list[schemas.UserOut])
def list_users(db: Session = Depends(get_db)):
    return crud.get_users(db)


# ---------- COURSES ----------
@app.post("/courses/", response_model=schemas.CourseOut)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db, course)


@app.get("/courses/", response_model=list[schemas.CourseOut])
def list_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)


# ---------- ENROLLMENTS ----------
@app.post("/enroll/", response_model=schemas.EnrollmentOut)
def enroll(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    # optional validation
    course = crud.get_course_by_id(db, enrollment.course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    return crud.enroll_user(db, enrollment)


@app.get("/enrollments/", response_model=list[schemas.EnrollmentOut])
def list_enrollments(db: Session = Depends(get_db)):
    return crud.get_enrollments(db)

