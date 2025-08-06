def apply_top_hat(image_path, kernel_size=(5, 5)):
    img = cv2.imread(image_path, 0)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
    top_hat = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, kernel)
    return top_hat
