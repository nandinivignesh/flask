from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Appointment(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    patient_name = db.Column(db.String(100))
    email = db.Column(db.String(120))
    doctor = db.Column(db.String(100))
    date = db.Column(db.String(20))
    time = db.Column(db.String(20))

    status = db.Column(db.String(20), default="Pending")