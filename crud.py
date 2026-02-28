from sqlalchemy.orm import Session
from . import models, schemas


# ---------- USER CRUD ----------
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db: Session):
    return db.query(models.User).all()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


# ---------- COURSE CRUD ----------
def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(title=course.title, description=course.description)
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def get_courses(db: Session):
    return db.query(models.Course).all()


def get_course_by_id(db: Session, course_id: int):
    return db.query(models.Course).filter(models.Course.id == course_id).first()


# ---------- ENROLLMENT CRUD ----------
def enroll_user(db: Session, enrollment: schemas.EnrollmentCreate):
    db_enroll = models.Enrollment(user_id=enrollment.user_id, course_id=enrollment.course_id)
    db.add(db_enroll)
    db.commit()
    db.refresh(db_enroll)
    return db_enroll


def get_enrollments(db: Session):
    return db.query(models.Enrollment).all()

