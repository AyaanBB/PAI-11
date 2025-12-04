import cv2
import numpy as np
gray = cv2.imread('input.jpg', 0)
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
cv2.imshow('Threshold', thresh)
(h, w) = thresh.shape[:2]
M = cv2.getRotationMatrix2D((w//2, h//2), 60, 1)
rotated = cv2.warpAffine(thresh, M, (w, h))
cv2.imshow('Rotated', rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()
