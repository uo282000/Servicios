quit
quit;
exit
ls /var/lib/prosody
exit
exit
prosodyctl cert generate ingserv123
ls /var/lib/prosody
exit
prosodyctl adduser TUUSUARIO@ingserv123
prosodyctl adduser bot@ingserv123
exit
cd ~/Servicios/Practica6/prosody/bot
python3 bot.py
exit
prosodyctl adduser bot@ingserv123
prosodyctl adduser TUUSUARIO@ingserv123
exit
