import cv2

image = cv2.imread("C:/Users/mufna/Documents/python/img/im.jpg")
if image is None:
    print("Error: Image not found.")
else:
    bigger = cv2.resize(image, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_LINEAR)
    smaller = cv2.resize(image, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    cv2.imshow("Original", image)
    cv2.imshow("Bigger", bigger)
    cv2.imshow("Smaller", smaller)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
