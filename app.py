import smtplib
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))



EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT"))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

recipients = [
    "devireddymeghana268@gmail.com",
    "yarramreddy.ramya4@gmail.com",
    "nandinigangula506@gmail.com"
]

message = """Subject: Holidays Intivitation
Hello,

This is your friend Kesagani Mounika.
 I hpoe your well.Please come to my hometown for festival holidays.

Regards,
Kesagani Mounika,
kesaganimounika24@gmail.com
"""

server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
server.starttls()
server.login(EMAIL_USER, EMAIL_PASSWORD)

for receiver in recipients:
    server.sendmail(EMAIL_USER, receiver, message)
    print(f"Email sent successfully to {receiver}")

server.quit()
