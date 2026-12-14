import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'northsouth-triangle-dev-secret-2026')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Automatically uses SQLite locally and PostgreSQL in production
    _db_url = os.environ.get('DATABASE_URL', 'sqlite:///northsouth_triangle.db')
    if _db_url.startswith('postgres://'):
        _db_url = _db_url.replace('postgres://', 'postgresql://', 1)
    SQLALCHEMY_DATABASE_URI = _db_url
