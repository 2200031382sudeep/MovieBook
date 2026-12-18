import os
from urllib.parse import quote_plus
from dotenv import load_dotenv

load_dotenv()  # reads the .env file


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-key")

    database_url = os.getenv("DATABASE_URL")
    if database_url:
        if database_url.startswith("postgres://"):
            database_url = database_url.replace("postgres://", "postgresql://", 1)
        if database_url.startswith("postgresql://"):
            database_url = database_url.replace("postgresql://", "postgresql+psycopg2://", 1)
        SQLALCHEMY_DATABASE_URI = database_url
    else:
        _user = os.getenv("DB_USER", "root")
        _password = quote_plus(os.getenv("DB_PASSWORD", ""))
        _host = os.getenv("DB_HOST", "localhost")
        _port = os.getenv("DB_PORT", "3306")
        _name = os.getenv("DB_NAME", "moviebook_db")
        SQLALCHEMY_DATABASE_URI = (
            f"mysql+pymysql://{_user}:{_password}@{_host}:{_port}/{_name}?charset=utf8mb4"
        )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
