import cv2 as cv

from OpenCV.Read.rescale import rescaleFrame

path = '../../Photos/lady.jpg'
img = cv.imread(path)

resizeImg = rescaleFrame(img, scale=0.8)
cv.imshow('Person', resizeImg)

gray = cv.cvtColor(resizeImg, cv.COLOR_BGR2GRAY)
cv.imshow('Gray Person', gray)

haar_cascade = cv.CascadeClassifier('haar_face.xml')

faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=8)

print(f'Number of faces detected: {len(faces_rect)}')

for (x, y, w, h) in faces_rect:
    cv.rectangle(resizeImg, (x, y), (x + w, y + h), (0, 255, 0), thickness=2)
cv.imshow('Face Detected', resizeImg)

cv.waitKey(0)
cv.destroyAllWindows()