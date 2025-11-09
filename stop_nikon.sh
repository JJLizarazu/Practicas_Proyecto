#!/bin/bash

# 1. VERIFICAR PERMISOS
if [ "$EUID" -ne 0 ]; then 
  echo "Error: Por favor, ejecuta este script con sudo."
  echo "Ejemplo: sudo ./stop_nikon.sh"
  exit
fi

echo "--- DETENIENDO STREAM DE NIKON ---"

# 2. MATAR LOS PROCESOS DE STREAMING
echo "✅ 1/2: Deteniendo gphoto2 y ffmpeg..."
pkill -f gphoto2
pkill -f ffmpeg

# 3. DESCARGAR EL DRIVER VIRTUAL
echo "✅ 2/2: Descargando el driver de /dev/video2..."
modprobe -r v4l2loopback

echo "---"
echo "✅ ¡Limpieza completa!"
