from fastapi import FastAPI, HTTPException
import os
import psycopg

app = FastAPI(title="CloudOps Portal")

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "cloudops")
DB_USER = os.getenv("DB_USER", "clouduser")
DB_PASSWORD = os.getenv("DB_PASSWORD")


@app.get("/")
def home():
    return {
        "message": "Welcome to CloudOps Portal",
        "application": "CloudOps",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/db-health")
def database_health():
    try:
        with psycopg.connect(
            host=DB_HOST,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            connect_timeout=3
        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

        return {"database": "connected", "status": "healthy"}

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable"
        )
