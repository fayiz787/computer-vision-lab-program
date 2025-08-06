import cv2
import numpy as np

image = cv2.imread("C:/Users/mufna/Documents/python/img/im.jpg")
h, w = image.shape[:2]

pts1 = np.float32([[0, 0], [w-1, 0], [0, h-1], [w-1, h-1]])
pts2 = np.float32([[50, 50], [w-100, 50], [50, h-100], [w-100, h-100]])

M = cv2.getPerspectiveTransform(pts1, pts2)

perspective = cv2.warpPerspective(image, M, (w, h))

cv2.imwrite("perspective.jpg", perspective)
