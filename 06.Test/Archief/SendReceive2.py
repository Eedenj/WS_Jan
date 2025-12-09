import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# Email settings
sender_email = "jan.van.eeden@gmx.com"
receiver_email = "jan.van.eeden@gmx.com"
subject = "Subject of the Email"
body = "This is the email body."

# Attachment settings
attachment_path = "/home/pi/Weerstation/06.Test/opzet.py"  # Replace with the path to your attachment

# SMTP server settings (for Gmail)
smtp_server = "smtp.gmail.com"
smtp_port = 465
smtp_username = "jan.van.eeden@gmx.com"
smtp_password = "Mankie2202"

# Create the email message
msg = MIMEMultipart()
msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = subject
msg.attach(MIMEText(body, 'plain'))

# Attach the file
filename = attachment_path.split("/")[-1]
attachment = open(attachment_path, "rb")
part = MIMEBase('application', 'octet-stream')
part.set_payload((attachment).read())
encoders.encode_base64(part)
part.add_header('Content-Disposition', "attachment; filename= %s" % filename)
msg.attach(part)

# Connect to the SMTP server and send the email
try:
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()
    server.login(smtp_username, smtp_password)
    text = msg.as_string()
    server.sendmail(sender_email, receiver_email, text)
    server.quit()
    print("Email sent successfully with attachment!")
except Exception as e:
    print("Error: Unable to send email.", e)
#Make sure to replace the placeholder values with your actual email addresses, subject, and attachment path. Also, you will need to enable "Less secure apps" in your Gmail account settings or use an "App Password" if you have two-factor authentication enabled for Gmail.






