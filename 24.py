def apply_black_hat(image_path, kernel_size=(5, 5)):
    img = cv2.imread(image_path, 0)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
    black_hat = cv2.morphologyEx(img, cv2.MORPH_BLACKHAT, kernel)
    return black_hat
