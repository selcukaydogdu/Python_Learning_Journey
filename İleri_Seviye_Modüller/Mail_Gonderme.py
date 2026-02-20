import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import sys
import os


# Şifreyi doğrudan yazmak yerine sistemden çekiyoruz
sifre = os.getenv("GMAIL_SIFRE")

mesaj = MIMEMultipart()

mesaj["From"] = "selcukay87@gmail.com"

mesaj["To"] = "selcukay87@gmail.com"

mesaj["Subject"] = "Smtp Mail Gönderme"


yazi = """

Smtp ile mail gönderiyorum.

Selçuk Aydoğdu


"""


mesaj_govdesi = MIMEText(yazi,"plain")

mesaj.attach(mesaj_govdesi)

try:
    mail = smtplib.SMTP("smtp.gmail.com",587)

    mail.ehlo()

    mail.starttls()

    mail.login("selcukay87@gmail.com", sifre)

    mail.sendmail(mesaj["From"],mesaj["To"],mesaj.as_string())

    print("Mail Başarıyla Gönderildi....")

    mail.close()

except Exception as e:
    sys.stderr.write(f"Bir sorun oluştu! Hata mesajı: {e}\n")
    sys.stderr.flush()







