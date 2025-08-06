import cv2
import numpy as np
import matplotlib.pyplot as plt

def analyze_color_histogram(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Image not found or path is incorrect.")
        return
    colors = ('b', 'g', 'r')
    plt.figure()
    plt.title("Color Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    for i, color in enumerate(colors):
        hist = cv2.calcHist([image], [i], None, [256], [0, 256])
        plt.plot(hist, color=color)
        plt.xlim([0, 256])
    plt.tight_layout()
    plt.show()

analyze_color_histogram("C:/Users/mufna/Documents/python/img/im.jpg")
