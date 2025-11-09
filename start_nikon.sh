#!/bin/bash

# 1. VERIFICAR PERMISOS
# Este script necesita 'sudo' para cargar drivers (modprobe)
if [ "$EUID" -ne 0 ]; then 
  echo "Error: Por favor, ejecuta este script con sudo."
  echo "Ejemplo: sudo ./start_nikon.sh"
  exit
fi

echo "--- INICIANDO NIKON P900 PARA SYNTHIA ---"

# 2. CARGAR EL DRIVER VIRTUAL
echo "✅ 1/4: Cargando el driver de la cámara virtual..."
modprobe v4l2loopback video_nr=2 card_label="Nikon P900"
echo "    Driver cargado en /dev/video2"

# 3. ESPERAR A LA CÁMARA
echo "✅ 2/4: Esperando conexión de la cámara..."
echo "    (Por favor, conecta y enciende tu Nikon ahora)."
until gphoto2 --auto-detect | grep -q "Nikon Coolpix P900"; do
    sleep 2
done
echo "    ¡Nikon P900 detectada!"

# 4. MATAR AL "LADRÓN" DE PROCESOS
echo "✅ 3/4: Matando procesos conflictivos de Ubuntu..."
pkill -f gvfs-gphoto2-volume-monitor
sleep 1 # Darle un segundo para que se libere

# 5. INICIAR EL STREAM (en segundo plano)
echo "✅ 4/4: ¡Iniciando streaming en segundo plano!"
# Usamos 'nohup' para que siga corriendo si cierras la terminal
# Usamos '&' al final para que corra en "background"
nohup gphoto2 --stdout --capture-movie | ffmpeg -i - -vcodec rawvideo -pix_fmt yuyv422 -f v4l2 /dev/video2

sleep 2 # Darle tiempo a que inicie

echo "---"
echo "✅ ¡LISTO! El stream está activo en /dev/video2."
echo "Puedes usar tu script de Python o 'cheese -d /dev/video2' para ver."
echo "Para detenerlo, ejecuta: sudo ./stop_nikon.sh"
