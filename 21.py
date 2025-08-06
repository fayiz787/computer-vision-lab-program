import cv2
import numpy as np

def apply_opening(image_path, kernel_size=(5, 5)):
    img = cv2.imread(image_path, 0)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
    opened = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
    return opened
