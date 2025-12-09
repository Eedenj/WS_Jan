# Deze werkt!!!
## Let op Zet bij Google een lagere beveiliginsdrempel in.
# Importeer bibliotheek voor systeem functies.
import os
# Importeer de smtplib voor email functies.
import smtplib
# Importeer de email modules.
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
# Importeer bibliotheek voor bijlage van plaatjes.
from email.mime.image import MIMEImage
# Importeer bibliotheek voor bijlage van andere bestanden.
from email.mime.application import MIMEApplication
 
# Definieer email adressen.
adres_naar = 'jan.van.eeden@gmx.com'
adres_van = 'jan.van.eeden@gmx.com'
 
# Definieer SMTP email server gegevens.
smtp_server = 'mail.gmx.com'
smtp_gebruiker = 'jan.van.eeden@gmx.com'
smtp_wachtwoord = 'Mankie2202'
smtp_poort  = '587'
 
# Bouw de email op.
msg = "\r\n".join([
  "From: " + adres_van,
  "To: " + adres_naar,
  "Subject: Weerbericht",
  "",
  "Er is een maximale luchtdrukwaarde bereikt!"
  ])
 
# Stuur het bericht via de SMTP server.
s = smtplib.SMTP(smtp_server, smtp_poort)
s.ehlo()
s.starttls()
s.login(smtp_gebruiker, smtp_wachtwoord)
s.sendmail(adres_van, adres_naar, msg)
s.quit()
print (msg)
print ('Klaar')
