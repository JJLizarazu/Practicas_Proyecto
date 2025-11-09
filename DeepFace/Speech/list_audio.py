import pyaudio
import sys

# La biblioteca SpeechRecognition usa PyAudio internamente.
# Listamos todos los dispositivos que PyAudio puede ver.

p = pyaudio.PyAudio()
info = p.get_host_api_info_by_index(0)
numdevices = info.get('deviceCount')

print("---------------------------------")
print("Lista de Dispositivos de Audio:")
print("---------------------------------")

for i in range(0, numdevices):
    device = p.get_device_info_by_host_api_device_index(0, i)

    # 1. Si es un dispositivo de entrada (micrófono), lo listamos.
    if (device.get('maxInputChannels')) > 0:
        print(f"ÍNDICE {i}: {device.get('name')} (Canales: {device.get('maxInputChannels')})")

print("---------------------------------")