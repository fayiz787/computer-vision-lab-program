import cv2

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/DOWNLOAD.jpg")

x, y, w, h = 100, 100, 82, 48  
roi = image[y:y+h, x:x+w]

image[0:h, 0:w] = roi

cv2.imwrite("roi_pasted.jpg", image)
