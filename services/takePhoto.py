import cv2
import time

def take_photo():

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera not found ❌")
        return

    ret, frame = cap.read()

    if ret:
        filename = f"makima/photo_{int(time.time())}.png"
        cv2.imwrite(filename, frame)
        print("Photo saved ✅", filename)
    else:
        print("Failed to capture ❌")

    cap.release()
    return filename
