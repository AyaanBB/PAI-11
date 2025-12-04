import cv2
import numpy as np
blank = np.zeros((400,400,3), np.uint8)
cv2.rectangle(blank, (50,50), (200,200), (255,0,0), 3)
cv2.circle(blank, (300,300), 50, (0,255,0), -1)
cv2.imshow('Shapes', blank)
cv2.waitKey(0)
cv2.destroyAllWindows()
