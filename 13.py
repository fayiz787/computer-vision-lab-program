import cv2
import numpy as np

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/DOWNLOAD.jpg")

pts1 = np.float32([[50, 50], [200, 50], [50, 200]])
pts2 = np.float32([[10, 100], [200, 50], [100, 250]])

M = cv2.getAffineTransform(pts1, pts2)

affine = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))

cv2.imwrite("affine.jpg", affine)
