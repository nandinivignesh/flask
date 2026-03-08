from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message
from models import db, Appointment

app = Flask(__name__)

app.secret_key = "secret"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///clinic.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Email Config
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = "yourgmail@gmail.com"
app.config["MAIL_PASSWORD"] = "your_app_password"

db.init_app(app)
mail = Mail(app)


@app.before_request
def create_tables():
    db.create_all()


# Patient Booking Page
@app.route("/", methods=["GET","POST"])
def book():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        doctor = request.form["doctor"]
        date = request.form["date"]
        time = request.form["time"]

        appointment = Appointment(
            patient_name=name,
            email=email,
            doctor=doctor,
            date=date,
            time=time
        )

        db.session.add(appointment)
        db.session.commit()

        flash("Appointment booked successfully!")

        return redirect("/")

    return render_template("book.html")


# Doctor Dashboard
@app.route("/doctor")
def doctor():

    appointments = Appointment.query.all()

    return render_template("doctor_dashboard.html", appointments=appointments)


# Confirm Appointment
@app.route("/confirm/<int:id>")
def confirm(id):

    appointment = Appointment.query.get(id)
    appointment.status = "Confirmed"

    db.session.commit()

    # Send Reminder Email
    msg = Message(
        "Appointment Reminder",
        sender=app.config["MAIL_USERNAME"],
        recipients=[appointment.email]
    )

    msg.body = f"""
Hello {appointment.patient_name},

Your appointment with {appointment.doctor}
is confirmed on {appointment.date} at {appointment.time}.

Thank you.
"""

    mail.send(msg)

    return redirect("/doctor")


if __name__ == "__main__":
    app.run(debug=True)