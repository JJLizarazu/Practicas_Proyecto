import cv2 as cv

from OpenCV.Read.rescale import rescaleFrame

path = '../../Photos/cat1.jpg'

img = cv.imread(path)

resizeImg = rescaleFrame(img, scale=0.5)

cv.imshow('Cat', resizeImg)

gray = cv.cvtColor(resizeImg, cv.COLOR_BGR2GRAY)

blur = cv.GaussianBlur(gray, (5, 5), cv.BORDER_DEFAULT)
cv.imshow('Blur', blur)

cv.imshow('Gray Cat', gray)

canny = cv.Canny(resizeImg, 125, 175, apertureSize=3)
cv.imshow('Canny', canny)

contours, hierarchies = cv.findContours(blur, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
print(f'{len(contours)} contour(s) found')


cv.waitKey(0)
cv.destroyAllWindows()