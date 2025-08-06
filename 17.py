import cv2

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/DOWNLOAD.jpg")
watermark_text = "© Derek"


font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(image, watermark_text, (10, image.shape[0] - 10), font, 1, (255, 255, 255), 2)

cv2.imwrite("watermarked.jpg", image)
