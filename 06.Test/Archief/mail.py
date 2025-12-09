import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Instellingen voor de e-mail
sender_email = "jan.van.eeden@gmx.com"
receiver_email = "jan.van.eeden@gmail.com"
subject = "Onderwerp van de e-mail"
body = "Dit is de inhoud van de e-mail."

# Maak een MIMEText-object voor de e-mailinhoud
msg = MIMEMultipart()
msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = subject
msg.attach(MIMEText(body, 'plain'))

# Verbinding maken met de SMTP-server van de verzendende e-mailprovider (bijvoorbeeld Gmail)
smtp_server = "mail.gmx.com"
smtp_port = 465
smtp_username = "jan.van.eeden@gmx.com"
smtp_password = "Mankie2202"

# Verbinden en inloggen op de SMTP-server
server = smtplib.SMTP(smtp_server, smtp_port)
server.starttls()
server.login(smtp_username, smtp_password)

# Verstuur de e-mail
server.sendmail(sender_email, receiver_email, msg.as_string())

# Verbreek de verbinding
server.quit()

print("E-mail verzonden!")
