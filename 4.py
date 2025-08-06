import cv2
import numpy as np
image = cv2.imread("C:/Users/mufna/Documents/python/img/im.jpg")
if image is None:
    print("Error: Image not found or path is incorrect.")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    comparison = np.hstack((gray, equalized))
    cv2.imshow("Original vs Equalized", comparison)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
