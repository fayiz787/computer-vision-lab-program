import cv2
import numpy as np

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/DOWNLOAD.jpg")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray = np.float32(gray)

dst = cv2.cornerHarris(gray, blockSize=2, ksize=3, k=0.04)

dst = cv2.dilate(dst, None)

image[dst > 0.01 * dst.max()] = [0, 0, 255]

cv2.imwrite("harris_corners.jpg", image)
