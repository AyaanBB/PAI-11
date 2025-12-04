import cv2
import numpy as np
image = cv2.imread('input.jpg')
blur = cv2.GaussianBlur(image, (7,7), 0)
cv2.imshow('Blur', blur)
cropped = image[50:200, 50:200]
cv2.imshow('Cropped', cropped)
cv2.waitKey(0)
cv2.destroyAllWindows()
