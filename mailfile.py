import smtplib

from smtplib import SMTPException
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def send_mail(title, to, subject):
    msg = MIMEMultipart('alternative')
    msg['From'] = 'pi_notification@petrokazakhstan.com'
    msg['To'] = to
    msg['Subject'] = subject
    msg.attach(MIMEText(title, 'html')) # если вместо html ставить plain, почему-то сообщения попадает в спам
    
    with smtplib.SMTP('10.65.9.11', 25) as s:
        s.send_message(msg)
        print("уведомление отправлено")