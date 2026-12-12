import cv2 as cv

# Draw rectangle on the image
img = cv.imread('media/cat_dog_1.jpg')

cv.rectangle(img, (50, 700), (400, 1000), (0, 255, 0), 3)
cv.putText(img, 'I am so pretty', (80, 750), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

cv.imshow('cat_dog_1', img)

cv.waitKey(0)
cv.destroyAllWindows()


