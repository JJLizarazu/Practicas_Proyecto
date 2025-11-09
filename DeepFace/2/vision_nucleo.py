import cv2 as cv
from deepface import DeepFace

cap = cv.VideoCapture(2)

cascada_path = cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
face = cv.CascadeClassifier(cascada_path)

r = 0
g = 0
b = 255

if not cap.isOpened():
    print("No se puede ejecutar el proceso")
    exit()

frame_counter = 0
dominant_emotion = "---"

while True:
    ret, frame = cap.read()
    if not(ret):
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
        except Exception as e:
            dominant_emotion = "---"

    frame_counter += 1

    faces = face.detectMultiScale(frame)

    if dominant_emotion == "happy":
        r = 0
        g = 255
        b = 0
        for (x, y, w, h) in faces:
            cv.rectangle(frame, (x, y), (x + w, y + h), (r, g, b), 2)
    elif dominant_emotion == "angry" or dominant_emotion == "sad":
        r = 255
        g = 0
        b = 0
        for (x, y, w, h) in faces:
            cv.rectangle(frame, (x, y), (x + w, y + h), (r, g, b), 2)
    else:
        r = 0
        g = 0
        b = 255
        for (x, y, w, h) in faces:
            cv.rectangle(frame, (x, y), (x + w, y + h), (r, g, b), 2)

    font = cv.FONT_HERSHEY_SIMPLEX
    cv.putText(
        frame,
        dominant_emotion,
        (50, 50),
        font,
        1,
        (0, 255, 0),
        2,
        cv.LINE_AA
    )

    cv.imshow("NUCLEO", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()
