import os
import csv
from .worker import celery
from celery.schedules import crontab
from app.models import User, ReserveParkingSpot
from jinja2 import Template
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders


def send_email(email, subject, email_content, attachment=None): 
    # Define email server and credentials
    smtp_server_host = "localhost"
    smtp_port = 1025
    sender_email = "admin@main.com"
    sender_password = ""

       # Create the email message
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = email
    msg["Subject"] = subject

    # Attach the HTML content to the email
    msg.attach(MIMEText(email_content, "html"))

     # Attach the CSV file
    if attachment:
        with open(attachment, "rb") as attachment_content:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment_content.read())
            encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(attachment)}")
        
        msg.attach(part)

    # Set up email server
    server = smtplib.SMTP(host=smtp_server_host, port=smtp_port)
    server.login(sender_email, sender_password)
    server.send_message(msg)
    server.quit()
    print("Email sent successfully")


def get_html_report(name, data):
    with open("app/report.html", "r") as file:
        jinja_template = Template(file.read())
        html_report = jinja_template.render(name=name, data=data)
        
        return html_report


@celery.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    # Calls test  every 40 seconds.
    #sender.add_periodic_task(40.0, monthly_report.s(), name='report test at every 10 seconds')

    # Calls test every 30 seconds
    #sender.add_periodic_task(30.0, daily_reminder.s(), name='daily_reminder_test')

    # Executes every Monday morning at 6:30 p.m.
    sender.add_periodic_task(
        crontab(hour=18, minute=30),
        daily_reminder.s(),
        name='daily_reminder at 6:30 p.m.',
    )

    #Executes every 1st of every month
    sender.add_periodic_task(
        crontab (day_of_month='1', month_of_year='*'),
        monthly_report.s(),
        name='monthly_report at 1st of every month',
        )


@celery.task
def test(arg):
    print(arg) 

@celery.task
def daily_reminder():
    customers = User.query.filter_by(role='user').all()
    for customer in customers:
        msg = f"<h1>Hi { customer.name }! You haven't made a reservation today</h1>"
        send_email(email=customer.email, subject="Reservation Reminder", email_content=msg)
    print("Reminder Sent")


@celery.task
def monthly_report():
    customers = User.query.filter_by(role='user').all()
    for customer in customers:
        reservations = ReserveParkingSpot.query.filter_by(user_id=customer.id).all()
        reservation_details = []
        for reservation in reservations:
            temp_reservation = []
            temp_reservation.append(reservation.parking_timestamp)
            temp_reservation.append(reservation.leaving_timestamp)
            temp_reservation.append(reservation.parking_cost)
            temp_reservation.append(reservation.vehicle_number)
            temp_reservation.append(reservation.spot_id)
            reservation_details.append(temp_reservation)

        html_report = get_html_report(name=customer.name, data=reservation_details)
        send_email(email=customer.email, subject="Monthly Reservation Report", email_content=html_report)

    print("Report Sent")
 

def data_export(reservation_history, email): # reservation_history is a list of dictionaries
    with open('data_export.csv', 'w', newline='') as csvfile:
        fieldnames = ['parking_timestamp', 'leaving_timestamp', 'parking_cost', 'vehicle_number', 'spot_id', 'lot_id']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(reservation_history)

    send_email(email=email, email_content="Please find the exported data attached", 
               subject="Reservation Data Export", attachment="data_export.csv")
    
    print("Data exported successfully")