import cv2 as cv
import matplotlib.pyplot as plt
from deepface import DeepFace

cascada_path = cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
face = cv.CascadeClassifier(cascada_path)

eye_path = cv.data.haar_cascades + 'haarcascade_eye.xml'
eye = cv.CascadeClassifier(eye_path)

if face.empty():
    print("No face detected")
    exit()

cap = cv.VideoCapture(0)

if not (cap.isOpened()):
    print("Error opening video stream or file")
    exit()

frame_counter = 0
dominant_emotion = "-----"

while True:
    ret, frame = cap.read()

    if not(ret):
        print("No frame")
        break

    if frame_counter % 15 == 0:
        try:
            result = DeepFace.analyze(frame,
                                      actions=['emotion'],
                                      enforce_detection=False)
            print(result)

            dominant_emotion = result[0]['dominant_emotion']
            print(dominant_emotion)

        except Exception as e:
            dominant_emotion = "---"

    frame_counter += 1

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    faces = face.detectMultiScale(gray, 1.1, 5)

    for (x, y, w, h) in faces:
        cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    font = cv.FONT_HERSHEY_SIMPLEX

    cv.putText(
        frame,
        dominant_emotion,
        (50, 50),
        font, 1,
        (0, 0, 255),
        2,
        cv.LINE_AA
    )

    cv.imshow('Video Recognition', frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()