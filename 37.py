def sharpen_image(image_path):
    import cv2
    import numpy as np

    img = cv2.imread(image_path)
    kernel = np.array([[0, -1, 0],
                       [-1, 5,-1],
                       [0, -1, 0]])
    sharpened = cv2.filter2D(img, -1, kernel)
    return sharpened
