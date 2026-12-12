import cv2 as cv

img = cv.imread('media/cat_dog_1.jpg')

cv.imshow('cat_dog_1', img)

cv.waitKey(0)
cv.destroyAllWindows()

