import sys
import smtplib
import email.message
import email.utils

if len(sys.argv) < 2:
    print('Uso: python3 enviame_un_email.py "mensaje"')
    sys.exit(1)

server = "relay.uniovi.es"
port = 25
fromaddr = "uo282000@uniovi.es"
toaddr = "uo282000@uniovi.es"
subject = "Prueba de autoria: envio de email con Python"
data = sys.argv[1]

mensaje = email.message.EmailMessage()
mensaje['From'] = fromaddr
mensaje['To'] = toaddr
mensaje['Subject'] = subject
mensaje['Date'] = email.utils.formatdate(localtime=True)
mensaje['Message-ID'] = email.utils.make_msgid()
mensaje.set_content(data)

s = smtplib.SMTP(server, port)
s.set_debuglevel(1)
s.sendmail(fromaddr, toaddr, mensaje.as_bytes())
s.quit()