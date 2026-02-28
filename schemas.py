from pydantic import BaseModel, EmailStr
from typing import Optional, List


# ---------- USER ----------
class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    pass


class UserOut(UserBase):
    id: int

    class Config:
        from_attributes = True


# ---------- COURSE ----------
class CourseBase(BaseModel):
    title: str
    description: Optional[str] = None


class CourseCreate(CourseBase):
    pass


class CourseOut(CourseBase):
    id: int

    class Config:
        from_attributes = True


# ---------- ENROLLMENT ----------
class EnrollmentCreate(BaseModel):
    user_id: int
    course_id: int


class EnrollmentOut(BaseModel):
    id: int
    user_id: int
    course_id: int

    class Config:
        from_attributes = True

