import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:postgres@db:5432/cricketdb'
    SQLALCHEMY_TRACK_MODIFICATIONS = False 