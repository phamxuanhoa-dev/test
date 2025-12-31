import os

from datetime import timedelta

class Config:
    SECRET_KEY = "super-secret-key"  # đổi khi triển khai
    REMEMBER_COOKIE_DURATION = timedelta(days=3)
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
