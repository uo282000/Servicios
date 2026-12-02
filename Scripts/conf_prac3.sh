#!/bin/bash

Salir inmediatamente si un comando falla

set -e

echo ""
echo "  Configurando entorno para Práctica de Servicios "
echo ""

echo "[1/4] Actualizando repositorios e instalando paquetes del sistema..."
sudo apt-get update
sudo apt-get install -y telnetd openbsd-inetd openssh-server python3-venv python3-pip

echo "[2/4] Configurando el servidor Telnet..."

Verificar si la línea ya existe en inetd.conf para no duplicarla

if ! grep -q "telnet stream tcp" /etc/inetd.conf; then
echo "telnet stream tcp nowait root /usr/sbin/tcpd /usr/sbin/telnetd" | sudo tee -a /etc/inetd.conf > /dev/null
echo "Línea añadida a /etc/inetd.conf"
else
echo "El servicio Telnet ya estaba configurado en /etc/inetd.conf"
fi

Reiniciar el demonio inetd para aplicar cambios

sudo systemctl restart inetutils-inetd || sudo /etc/init.d/openbsd-inetd restart
echo "Servicio inetd reiniciado."

echo "[3/4] Comprobando el servicio SSH..."
sudo systemctl enable ssh
sudo systemctl start ssh
echo "Servicio SSH activo."

echo "[4/4] Creando el entorno virtual de Python y descargando Paramiko..."

Crear el entorno en la ruta que pide la práctica si no existe

if [ ! -d "$HOME/paramikoenv" ]; then
python3 -m venv $HOME/paramikoenv
echo "Entorno virtual creado en ~/paramikoenv"
else
echo "El entorno virtual ya existe."
fi

Activar el entorno virtual e instalar dependencias

source $HOME/paramikoenv/bin/activate
pip install --upgrade pip
pip install paramiko

echo ""
echo " ✅ Instalación y configuración completada."
echo ""
echo ""
echo "👉 PARA EMPEZAR A TRABAJAR, ACTIVA EL ENTORNO EJECUTANDO:"
echo "   source ~/paramikoenv/bin/activate"
echo ""