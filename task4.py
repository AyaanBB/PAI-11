import cv2
import numpy as np
image = cv2.imread('input.jpg')
cv2.putText(image, 'Hello', (50,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
cv2.imshow('Text on Image', image)
blank = np.zeros((400,400,3), np.uint8)
cv2.putText(blank, 'Hello', (50,200), cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 3)
cv2.imshow('Text on Blank', blank)
cv2.waitKey(0)
cv2.destroyAllWindows()
