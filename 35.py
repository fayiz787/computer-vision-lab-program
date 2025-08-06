def enhance_contrast(image_path):
    import cv2

    img = cv2.imread(image_path, 0)
    enhanced = cv2.equalizeHist(img)
    return enhanced
