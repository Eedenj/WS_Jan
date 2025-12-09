#!/usr/bin/python3

import smtplib
mail = smtplib.SMTP('mail.gmx.com', 465)
sender = 'jan.van.eeden@gmx.com'
receivers = ['jan.van.eeden@gmx.com']

message = """From: From Person <from@fromdomain.com>
To: To Person <jan.van.eeden@gmx.com>
Subject: SMTP e-mail test

This is a test e-mail message.
"""

try:
   smtpObj = smtplib.SMTP('localhost')
   smtpObj.sendmail(sender, receivers, message)         
   print ("Successfully sent email")
except SMTPException:
   print ("Error: unable to send email")
