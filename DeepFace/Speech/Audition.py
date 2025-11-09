import speech_recognition as sr

# Parámetros USB estándar que PyAudio necesita
SAMPLE_RATE = 44100  # Frecuencia de muestreo estándar para micrófonos USB
CHUNK_SIZE = 1024  # Tamaño de buffer estándar

r = sr.Recognizer()

# --- Bloque de Calibración Inicial (Fuera del bucle) ---
try:
    # Creamos la fuente con los parámetros forzados
    # Esto inicializa la comunicación ALSA/PyAudio de manera explícita.
    mic_source = sr.Microphone(device_index=0, sample_rate=SAMPLE_RATE, chunk_size=CHUNK_SIZE)

    with mic_source as source:
        print("---------------------------------")
        print("✅ Micrófono USB (ÍNDICE 5) detectado.")

        # Calibración suave: Ahora debería funcionar porque la fuente se inicializó
        r.adjust_for_ambient_noise(source, duration=0.5)

        print("✅ Calibración completada.")
        print("---------------------------------")
except Exception as e:
    # Captura cualquier error de PyAudio, incluyendo el fallo de inicialización ALSA.
    print(f"\n❌ ERROR CRÍTICO DE HARDWARE: Fallo al abrir el stream de audio.")
    print("El driver ALSA no pudo acordar los parámetros con el micrófono.")
    print("Asegúrate de que el micrófono no esté siendo usado por otro programa (Zoom, etc.).")
    print(f"Detalle: {e}")
    exit()

# --- Bucle Principal (El script asume que la fuente ya está configurada) ---
while True:
    print("\n👂 Escuchando (Di 'adiós' o 'terminar' para salir)...")

    # Usamos la fuente ya configurada (mic_source)
    with mic_source as source:
        try:
            # Escucha con la fuente ya inicializada
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("❌ Silencio. Volviendo a escuchar.")
            continue
        except Exception as e:
            print(f"❌ Error durante la escucha: {e}")
            continue

    # --- Procesamiento y Transcripción ---
    try:
        texto = r.recognize_google(audio, language="es-ES")
        print(f"🗣️  Tú dijiste: {texto}")

        if "adiós" in texto.lower() or "terminar" in texto.lower():
            print("👋 Comando de salida detectado. Cerrando núcleo auditivo.")
            break

    except sr.UnknownValueError:
        print("❓ No se entendió el audio. Inténtalo de nuevo.")
    except sr.RequestError as e:
        print(f"❌ Error con el servicio de Google (¿Problemas de red?); {e}")

print("--- NÚCLEO AUDITIVO APAGADO ---")