# 🚀 FastAPI Task Management Project (with PostgreSQL + Alembic + Docker)

This project is a simple FastAPI-based backend application using **PostgreSQL**, **Alembic** for migrations, and **Docker Compose** for containerized setup.

---

## 🧠 Tech Stack

- **Backend:** FastAPI (Python 3.8)
- **Database:** PostgreSQL 15
- **ORM & Migrations:** SQLAlchemy + Alembic
- **Containerization:** Docker & Docker Compose

---

## 📁 Project Structure

task_project/
├── alembic/ # Alembic migrations folder
├── src/ # FastAPI application code
│ ├── main.py # Entry point for FastAPI
│ ├── models.py # SQLAlchemy models
│ ├── database.py # Database connection
│ └── routers/ # API routes
├── alembic.ini # Alembic configuration
├── requirements.txt # Python dependencies
├── Dockerfile # FastAPI app Docker image
├── docker-compose.yml # Multi-container setup
├── wait-for-db.sh # Script to wait for DB before starting app
└── README.md # Project documentation

---

## ⚙️ Environment Variables

Create a `.env` file in the project root directory and add the following:

```env
DATABASE_URL=postgresql://postgres:postgres@db:5432/task_db


sudo docker compose up --build

sudo docker compose down -v
sudo docker compose up --build --force-recreate


🧰 Alembic Migrations

Migrations run automatically when the app container starts (via wait-for-db.sh).

If you want to run manually:

docker exec -it fastapi_app alembic upgrade head


To create a new migration:

docker exec -it fastapi_app alembic revision --autogenerate -m "your message"


Once the container starts successfully, open in your browser:

👉 FastAPI root
http://localhost:8000

👉 Swagger API Docs
http://localhost:8000/docs


🔒 Authentication (Not Implemented Yet)

Authentication and authorization mechanisms are not implemented in this version.
There is no multi-factor authentication (MFA) either.

In future versions, we plan to implement:

JWT-based authentication for secure user sessions

Multi-factor authentication (MFA) by generating and verifying One-Time Passwords (OTP) via email or SMS

📘 Notes

This project was developed as part of an assignment to demonstrate backend design, ORM usage, and containerized setup.

Focus was given to database integration, migrations, and a clean modular structure.

Authentication and OTP modules will be added later for production readiness.