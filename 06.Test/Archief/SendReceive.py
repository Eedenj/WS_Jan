#!/usr/bin/python3
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

# E-mail instellingen
sender_email = "jan.van.eeden@gmx.com"
receiver_email = "jan.van.eeden@.com"
subject = "Onderwerp van de e-mail"
body = "Dit is de inhoud van de e-mail."

# Bijlage instellingen
attachment_path = "/home/pi/Weerstation/06.Test/opzet.py"  # Vervang dit met het pad naar je bijlage

# Verbinding maken met de SMTP-server (bijvoorbeeld Gmail)
smtp_server = "mail.gmx.com"
smtp_port = 465
smtp_username = "jan.van.eeden@gmx.com"
smtp_password = "Mankie2202"

# Maak een MIMEMultipart-object voor de e-mail
msg = MIMEMultipart()
msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = subject
msg.attach(MIMEText(body, 'plain'))

# Voeg de bijlage toe aan het e-mailbericht
with open(attachment_path, 'rb') as attachment:
    part = MIMEApplication(attachment.read(), Name="bijlage.pdf")
part['Content-Disposition'] = f'attachment; filename="{part["Name"]}"'
msg.attach(part)

# Verbinding maken en inloggen op de SMTP-server
server = smtplib.SMTP(smtp_server, smtp_port)
server.starttls()
server.login(smtp_username, smtp_password)

# Verstuur de e-mail met bijlage
server.sendmail(sender_email, receiver_email, msg.as_string())

# Verbreek de verbinding
server.quit()

print("E-mail met bijlage verzonden!")
Zorg ervoor dat je de variabelen sender_email, receiver_email, smtp_username, smtp_password, en attachment_path aanpast met de juiste gegevens. Houd er rekening mee dat je de SMTP-serverinstellingen moet aanpassen aan de SMTP-server van je e-mailprovider.
Dit voorbeeld gaat ervan uit dat de bijlage zich op het opgegeven pad bevindt. Zorg ervoor dat het pad naar je bijlage correct is opgegeven.





R
