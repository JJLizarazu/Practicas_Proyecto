import cv2 as cv
from deepface import DeepFace
import csv
import datetime
import os

cap = cv.VideoCapture(2)

path_cascada = cv.data.haarcascades + "haarcascade_frontalface_default.xml"
face = cv.CascadeClassifier(path_cascada)

ruta_csv = 'miregistro.csv'

if not cap.isOpened():
    print("No se puedo abrir la cámara")
    exit()

def inicializarCsv():
    if not os.path.exists(ruta_csv):
        with open(ruta_csv, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Timestamp', 'Emotion', 'Confidence'])
        print(f"Archivo creado exitosamente!: {ruta_csv}")

def saveData(data):
    with open(ruta_csv, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(data)

ContourRed = (0, 0, 255)
ContourGreen = (0, 255, 0)
ContourBlue = (255, 0, 0)

frame_counter = 0
dominant_emotion = "---"
confidentEmotion = 0.0

inicializarCsv()

while True:
    ret, frame = cap.read()
    if not ret:
        print("No se pudo leer el fotograma")
        break
    if frame_counter % 60 == 0:
        try:
            results = DeepFace.analyze(
                frame,
                actions=['emotion'],
                enforce_detection=False,
            )

            dominant_emotion = results[0]["dominant_emotion"]
            confidentEmotion = results[0]["emotion"][dominant_emotion]

            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            saveData([timestamp, dominant_emotion, f"{confidentEmotion:.2f}%"])
        except Exception as e:
            dominant_emotion = "---"
            confidentEmotion = 0.0
    frame_counter += 1

    if dominant_emotion == "happy":
        color = ContourGreen
    elif dominant_emotion == "sad" or dominant_emotion == "angry":
        color = ContourRed
    else:
        color = ContourBlue

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    faces = face.detectMultiScale(gray, 1.1, 5)

    for (x, y, w, h) in faces:
        cv.rectangle(frame, (x, y), (x + w, y + h), color, 2)

    text_display = f"{dominant_emotion}: {confidentEmotion:.1f}%"

    font = cv.FONT_HERSHEY_SIMPLEX
    cv.putText(frame, text_display, (x, y), font, 1, color, 2, cv.LINE_AA)

    cv.imshow("My Vision", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()

print(f"Sesión finalizada. Datos guardados en {ruta_csv}")


