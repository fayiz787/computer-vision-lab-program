def stylize_image(image_path):
    import cv2

    img = cv2.imread(image_path)
    stylized = cv2.stylization(img, sigma_s=60, sigma_r=0.6)
    return stylized
