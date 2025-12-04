import cv2
image = cv2.imread('input.jpg')
cv2.imshow('Original', image)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow('Grayscale', gray)
resized = cv2.resize(image, (300, 300))
cv2.imshow('Resized', resized)
cv2.waitKey(0)
cv2.destroyAllWindows()
