import cv2 as cv

path = '../../Photos/cat1.jpg'

img = cv.imread(path)

#cv.imshow('Cat', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
#cv.imshow('Cat Gray', gray)

blur = cv.GaussianBlur(gray, (5, 5), 0)
#cv.imshow('Cat Blur', blur)

canny = cv.Canny(blur, 50, 100)
#cv.imshow('Cat Canny', canny)

dilate = cv.dilate(canny, (5, 5), iterations=1)
cv.imshow('Dilate', dilate)

erode = cv.erode(dilate, (10, 10), iterations=1)
cv.imshow('Erode', erode)


cv.waitKey(0)
cv.destroyAllWindows()