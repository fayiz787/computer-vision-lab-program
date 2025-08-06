def blend_images(image1_path, image2_path, alpha=0.5):
    import cv2

    img1 = cv2.imread(image1_path)
    img2 = cv2.imread(image2_path)
    img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

    blended = cv2.addWeighted(img1, alpha, img2, 1 - alpha, 0)
    return blended
