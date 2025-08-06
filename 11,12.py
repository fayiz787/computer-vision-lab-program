import cv2
import numpy as np

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/DOWNLOAD.jpg")
h, w = image.shape[:2]

def rotate_y(image, angle_deg):
    angle_rad = np.deg2rad(angle_deg)
    d = np.sqrt(w**2 + h**2)
    focal = d
    alpha = angle_rad

    A1 = np.array([[1, 0, -w/2],
                   [0, 1, -h/2],
                   [0, 0, 0],
                   [0, 0, 1]])

    RX = np.array([[np.cos(alpha), 0, np.sin(alpha), 0],
                   [0, 1, 0, 0],
                   [-np.sin(alpha), 0, np.cos(alpha), 0],
                   [0, 0, 0, 1]])

    T = np.array([[1, 0, 0, 0],
                  [0, 1, 0, 0],
                  [0, 0, 1, focal],
                  [0, 0, 0, 1]])

    A2 = np.array([[focal, 0, w/2, 0],
                   [0, focal, h/2, 0],
                   [0, 0, 1, 0]])

    trans = A2 @ T @ RX @ A1
    trans = trans[:3, :4]

    rotated = cv2.warpPerspective(image, trans, (w, h))
    return rotated

rotated_180 = rotate_y(image, 180)
rotated_270 = rotate_y(image, 270)

cv2.imwrite("rotated_180.jpg", rotated_180)
cv2.imwrite("rotated_270.jpg", rotated_270)
