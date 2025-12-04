import cv2
import numpy as np
img1 = cv2.imread('input1.jpg')
img2 = cv2.imread('input2.jpg')
blended = cv2.addWeighted(img1, 0.5, img2, 0.5, 0)
cv2.imshow('Blended', blended)
gray = cv2.cvtColor(blended, cv2.COLOR_BGR2GRAY)
equ = cv2.equalizeHist(gray)
cv2.imshow('Histogram Equalized', equ)
cv2.waitKey(0)
cv2.destroyAllWindows()
