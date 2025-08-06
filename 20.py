import cv2
import numpy as np

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/DOWNLOAD.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

kernel = np.ones((5, 5), np.uint8)
dilated = cv2.dilate(gray, kernel, iterations=1)

cv2.imwrite("dilated.jpg", dilated)
