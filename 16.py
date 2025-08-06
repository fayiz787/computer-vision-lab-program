import cv2
import numpy as np

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/DOWNLOAD.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

sobel_combined = cv2.magnitude(sobelx, sobely)
sobel_combined = cv2.convertScaleAbs(sobel_combined)

cv2.imwrite("sobel.jpg", sobel_combined)
