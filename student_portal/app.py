from flask import Flask, render_template, request, redirect
from config import Config
from models import db, Student
from flask_mail import Mail, Message
from twilio.rest import Client
from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = "secret123"

db.init_app(app)
mail = Mail(app)

twilio_client = Client(
    app.config["TWILIO_ACCOUNT_SID"],
    app.config["TWILIO_AUTH_TOKEN"]
)

@app.before_request
def create_tables():
    db.create_all()


# Home / Registration
# @app.route("/", methods=["GET","POST"])
# def register():

#     if request.method == "POST":

#         name = request.form["name"]
#         email = request.form["email"]
#         phone = request.form["phone"]
#         course = request.form["course"]

#         student = Student(
#             name=name,
#             email=email,
#             phone=phone,
#             course=course
#         )

#         db.session.add(student)
#         db.session.commit()

#         return redirect("/")

#     return render_template("register.html")

@app.route("/", methods=["GET","POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        course = request.form["course"]

        student = Student(
            name=name,
            email=email,
            phone=phone,
            course=course
        )

        db.session.add(student)
        db.session.commit()

        flash("Application submitted successfully!", "success")

        return redirect("/")

    return render_template("register.html")

# Admin Panel
@app.route("/admin")
def admin():

    students = Student.query.all()

    return render_template("admin.html", students=students)


# Approve Student
@app.route("/approve/<int:id>")
def approve(id):

    student = Student.query.get(id)
    student.status = "Approved"

    db.session.commit()

    # Email Notification
    msg = Message(
        "Admission Approved",
        sender=app.config["MAIL_USERNAME"],
        recipients=[student.email]
    )

    msg.body = f"Hello {student.name}, your admission for {student.course} is approved."

    mail.send(msg)

    # SMS Notification
    twilio_client.messages.create(
        body=f"Hi {student.name}, your admission is approved!",
        from_=app.config["TWILIO_PHONE"],
        to=student.phone
    )

    return redirect("/admin")


if __name__ == "__main__":
    app.run(debug=True)