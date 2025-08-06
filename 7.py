import cv2

cap = cv2.VideoCapture("C:/Users/mufna/Documents/python/img/im.jpg")
if not cap.isOpened():
    print("Error: Video not found.")
else:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow("Normal Speed", frame)
        if cv2.waitKey(30) & 0xFF == ord('q'):  # Normal speed
            break
    cap.release()
    cv2.destroyAllWindows()

# Slow motion
cap = cv2.VideoCapture("C:/Users/mufna/Documents/python/img/im.jpg")
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow("Slow Motion", frame)
    if cv2.waitKey(100) & 0xFF == ord('q'):  # Slower
        break
cap.release()
cv2.destroyAllWindows()

# Fast motion
cap = cv2.VideoCapture("C:/Users/mufna/Documents/python/img/im.jpg")
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow("Fast Motion", frame)
    if cv2.waitKey(10) & 0xFF == ord('q'):  # Faster
        break
cap.release()
cv2.destroyAllWindows()
