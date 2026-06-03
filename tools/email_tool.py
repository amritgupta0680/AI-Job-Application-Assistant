import os
import smtplib

from dotenv import load_dotenv

from email.mime.text import MIMEText

from email.mime.multipart import MIMEMultipart

load_dotenv()


def send_email(
    receiver_email,
    subject,
    body
):

    smtp_username = os.getenv(
        "EMAIL_ADDRESS"
    )

    sender_password = os.getenv(
        "EMAIL_PASSWORD"
    )

    from_email = os.getenv(
        "SENDER_EMAIL",
        smtp_username
    )

    try:

        message = MIMEMultipart()

        message["From"] = from_email

        message["To"] = receiver_email

        message["Subject"] = subject

        message.attach(
            MIMEText(
                body,
                "plain"
            )
        )

        server = smtplib.SMTP(
            "smtp-relay.brevo.com",
            587
        )

        server.starttls()

        server.login(
            smtp_username,
            sender_password
        )

        server.send_message(
            message
        )

        server.quit()

        return True

    except Exception as e:

        print(e)

        return False