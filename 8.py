import cv2
import numpy as np

image = cv2.imread("C:/Users/mufna/Documents/python/img/im.jpg")
if image is None:
    print("Error: Image not found.")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    kernel = np.ones((5, 5), np.uint8)
    dilated = cv2.dilate(gray, kernel, iterations=1)
    cv2.imshow("Original", gray)
    cv2.imshow("Dilated", dilated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
