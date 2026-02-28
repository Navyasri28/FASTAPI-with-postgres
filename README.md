# 🎓 LMS FastAPI with PostgreSQL

A powerful and efficient RESTful backend for a **Learning Management System (LMS)**, built using **FastAPI** and **PostgreSQL** with **SQLAlchemy ORM**.

This project provides a comprehensive template for handling users, courses, and student enrollments with full CRUD capabilities.

---

## 🛠 Features

-   **User Management**: Register and list students.
-   **Course Management**: Create and track academic courses.
-   **Enrollment System**: Seamlessly enroll students into courses.
-   **Database Integration**: Robust PostgreSQL connectivity with SQLAlchemy.
-   **Automatic API Docs**: Interactive Swagger (`/docs`) and ReDoc (`/redoc`) documentation.

---

## 🚀 Tech Stack

-   **FastAPI** - High-performance web framework.
-   **PostgreSQL** - Reliable relational database.
-   **SQLAlchemy** - Feature-rich ORM.
-   **Pydantic** - Data validation and serialization.
-   **Uvicorn** - Lightning-fast ASGI server.
-   **python-dotenv** - Secure configuration management.

---

## 📂 Project Structure

-   `main.py`: Entry point for the FastAPI application.
-   `models.py`: Database models (User, Course, Enrollment).
-   `schemas.py`: Pydantic models for data validation.
-   `crud.py`: Logic for database operations.
-   `database.py`: Database connection and session management.
-   `requirements.txt`: Project dependencies.

---

## 🔧 Setup & Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/Navyasri28/FASTAPI-with-postgres.git
    cd FASTAPI-with-postgres
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**
    Create a `.env` file in the root directory:
    ```env
    DATABASE_URL=postgresql://user:password@localhost/dbname
    ```

5.  **Run the Application**
    ```bash
    uvicorn main:app --reload
    ```
    Access the interactive API docs at `http://127.0.0.1:8000/docs`.

---

## 📜 API Endpoints

### 👤 Users
- `POST /users/` - Create a new user.
- `GET /users/` - Retrieve all registered users.

### 📚 Courses
- `POST /courses/` - Add a new course.
- `GET /courses/` - Retrieve all available courses.

### 📝 Enrollments
- `POST /enroll/` - Enroll a user in a specific course.
- `GET /enrollments/` - Retrieve all student enrollments.
