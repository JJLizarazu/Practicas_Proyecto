import cv2 as cv

from OpenCV.Read.rescale import rescaleFrame

#path = 'Photos/cat2.jpg'

#img = cv.imread(path)

#cv.imshow('cat2.jpg', img)

# READING VIDEOS

#capture = cv.VideoCapture(0)

#while True:
#    isTrue, frame = capture.read()
#    cv.imshow('Video', frame)

#    if cv.waitKey(1) & 0xFF == ord('d'):
#        break

#capture.release()
#cv.destroyAllWindows()

# PRACTICA 3

img = cv.imread('../../Photos/cat1.jpg')

resizeImg = rescaleFrame(img, scale=0.5)
cv.imshow('img', resizeImg)
cv.waitKey(0)