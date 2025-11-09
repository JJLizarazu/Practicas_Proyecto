import cv2 as cv
from deepface import DeepFace

path = '../../Photos/lady.jpg'
img = cv.imread(path)

try:
    results = DeepFace.analyze(
        img,
        actions=['emotion', 'age', 'gender', 'race']
    )

    print(" --- ANÁLISIS COMPLETO ---")

    for i, face_data in enumerate(results):
        print(f"\n--- CARA #{i+1} ---")
        print(f"Emocion Dominante: {face_data['dominant_emotion']}")
        print(f"Edad Aproximada: {face_data['age']}")
        print(f"Género Dominante: {face_data['dominant_gender']}")
        print(f"Coordenadas (caja): {face_data['region']}")
except Exception as e:
    print(f"Error: No se pudo analizar las caras {e}")