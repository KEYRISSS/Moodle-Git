import os

class Config:
    SECRET_KEY = "clave_secreta_gym"  
    SQLALCHEMY_DATABASE_URI = "sqlite:///gym.db"  
    SQLALCHEMY_TRACK_MODIFICATIONS = False