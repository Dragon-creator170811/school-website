from flask import Flask, render_template, request
from flask_mail import Mail, Message
import threading
import time

app = Flask(__name__)

# --------- Mail configuration ---------
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = 'DragonGroupOfSchools@gmail.com'  # Your Gmail
app.config['MAIL_PASSWORD'] = 'xbzr nvix vhoe kknt'    # <-- Paste your App Password here

mail = Mail(app)

# --------- Async email sending ---------
def send_email_async(subject, body):
    with app.app_context():
        msg = Message(
            subject=subject,
            sender=app.config['MAIL_USERNAME'],
            recipients=[app.config['MAIL_USERNAME']]  # Email goes to your Gmail
        )
        msg.body = body
        mail.send(msg)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        age = int(request.form.get("age"))
        gender = request.form.get("gender")
        ans = request.form.get("ans")
        reason = request.form.get("reason", "")
        email = request.form.get("email")

        # --------- Age-based logic & document type ---------
        if age >= 18:
            level = "University"
            request_doc = "Resume"
            fee = "$10,000"
            message = "You are eligible to join our University 🎓! Please submit your Resume."
        elif age >= 13:
            level = "High School"
            request_doc = "Student Profile"
            fee = "$7,500"
            message = "You are eligible to join our High School 🏫! Please submit your Student Profile."
        elif age >= 6:
            level = "School"
            request_doc = "Student Introduction"
            fee = "$5,000"
            message = "You are eligible to join our School 🏫! Please submit a Student Introduction."
        else:
            level = "Too Young"
            request_doc = None
            fee = None
            message = "You are too young to apply at this time."

        # --------- Prepare data dictionary for template ---------
        data = {
            "name": name,
            "age": age,
            "gender": gender,
            "ans": ans,
            "reason": reason,
            "level": level,
            "request_doc": request_doc,
            "fee": fee,
            "message": message,
            "email": email
        }

        # --------- Send email if eligible ---------
        if request_doc and email:
            email_body = f"""
New Admission Submission

Name: {name}
Age: {age}
Gender: {gender}
Level: {level}
Requested Document: {request_doc}
Applicant Email: {email}
Decision: {ans}
Reason (if any): {reason}
"""
            threading.Thread(
                target=send_email_async,
                args=("New Admission Submission", email_body)
            ).start()

        return render_template("result.html", data=data)

    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
