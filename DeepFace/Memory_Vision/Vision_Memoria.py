import cv2 as cv
from deepface import DeepFace
import csv
import datetime
import os

cap = cv.VideoCapture(2)

cascada_path = cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
face = cv.CascadeClassifier(cascada_path)

RUTA_CSV = 'registro_emociones.csv'

if not cap.isOpened():
    print("Error: No se pudo abrir la cámara.")
    exit()

def inicializar_csv():
    if not os.path.exists(RUTA_CSV):

        with open(RUTA_CSV, mode='w', newline='') as file:

            writer = csv.writer(file)

            writer.writerow(['Timestamp', 'Emotion', 'Confidence'])

        print(f"✅ Archivo CSV creado: {RUTA_CSV}")


def guardar_registro(data):

    with open(RUTA_CSV, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(data)


CAJA_VERDE = (0, 255, 0)
CAJA_ROJO = (0, 0, 255)
CAJA_AZUL = (255, 0, 0)

frame_counter = 0
dominant_emotion = "---"
emotion_confidence = 0.0

inicializar_csv()

while True:
    ret, frame = cap.read()
    if not ret:
        print("No se pudo leer el fotograma")
        break

    if frame_counter % 20 == 0:
        try:
            results = DeepFace.analyze(
                frame,
                actions=['emotion'],
                enforce_detection=False,
            )

            dominant_emotion = results[0]["dominant_emotion"]
            emotion_confidence = results[0]["emotion"][dominant_emotion]

            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            guardar_registro([timestamp, dominant_emotion, f"{emotion_confidence:.2f}%"])

        except Exception as e:
            dominant_emotion = "---"
            emotion_confidence = 0.0

    frame_counter += 1

    if dominant_emotion == "happy":
        color = CAJA_VERDE
    elif dominant_emotion == "angry" or dominant_emotion == "sad":
        color = CAJA_ROJO
    else:
        color = CAJA_AZUL

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    faces = face.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in faces:
        cv.rectangle(frame, (x, y), (x + w, y + h), color, 2)

    text_display = f"{dominant_emotion} ({emotion_confidence:.1f}%)"

    font = cv.FONT_HERSHEY_SIMPLEX
    cv.putText(
        frame,
        text_display,
        (50, 50),
        font, 1,
        color,
        2,
        cv.LINE_AA
    )

    cv.imshow("VISION MEMORIA", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()

print(f"Sesión finalizada. Datos guardados en {RUTA_CSV}")