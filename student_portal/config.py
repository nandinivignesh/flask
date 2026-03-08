import os

class Config:
    SECRET_KEY = "secretkey"

    SQLALCHEMY_DATABASE_URI = "sqlite:///students.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Mail Config
    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = "your_email@gmail.com"
    MAIL_PASSWORD = "your_app_password"

    # Twilio
    TWILIO_ACCOUNT_SID = "your_sid"
    TWILIO_AUTH_TOKEN = "your_token"
    TWILIO_PHONE = "+1234567890"

    