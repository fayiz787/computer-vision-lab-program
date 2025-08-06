def threshold_segmentation(image_path):
    import cv2

    img = cv2.imread(image_path, 0)
    _, thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

    return thresh
